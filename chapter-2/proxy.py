import http.server
import socketserver
import ssl
import threading
import os
import subprocess
import gzip
from http.client import HTTPConnection, HTTPSConnection
from urllib.parse import urlparse

proxy_host = "localhost"
proxy_port = 8080

"""
allowed_destinations = {
    ("localhost", 8000): ("127.0.0.1", 8000)
}
"""

cert_lock = threading.Lock()

def get_cert(hostname):          # no indentation
    os.makedirs("certs", exist_ok=True)
    crt, key = f"certs/{hostname}.crt", f"certs/{hostname}.key"

    with cert_lock:
        if not os.path.exists(crt):
            subprocess.run([
                "openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
                "-days", "30", "-keyout", key, "-out", crt,
                "-CA", "ca.crt", "-CAkey", "ca.key",
                "-subj", f"/CN={hostname}",
                "-addext", f"subjectAltName=DNS:{hostname}",
                "-addext", "basicConstraints=critical,CA:FALSE",
                "-addext", "extendedKeyUsage=serverAuth",
            ], check=True, capture_output=True)

    return crt, key

# TODO implement additional methods for proxy
class ProxyHandler(http.server.BaseHTTPRequestHandler):
    tunnel = None   # set by do_CONNECT for HTTPS
    def do_GET(self):
        self.handle_request("GET")

    def do_POST(self):
        self.handle_request("POST")
    
    def do_REQUEST(self):
        self.handle_request("REQUEST")

    def do_CONNECT(self):
        hostname, port = self.path.rsplit(":", 1)
        port = int(port)
        print(hostname, port)

        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(*get_cert(hostname))

        self.send_response(200, "Connection Established")
        self.end_headers()

        # the proxy now plays the TLS *server* toward the client
        self.connection = ctx.wrap_socket(self.connection, server_side=True)
        self.rfile = self.connection.makefile("rb")   # read decrypted data
        self.wfile = self.connection.makefile("wb")   # write data to be encrypted

        self.tunnel = (hostname, port)     # remember where this tunnel goes
        self.close_connection = False      # read another request from this socket

    def handle_request(self, method):
        print(f"Recieved {method} request from {self.client_address[0]} for URL: {self.path}")

        # fingerprint for the proxy
        self.headers.add_header("X-Modified-By", "SimpleProxy")

        target_url = urlparse(self.path)
        conn = None
        if self.tunnel:
            upstream_ctx = ssl.create_default_context()   # verifies the real server
            conn = HTTPSConnection(*self.tunnel, context=upstream_ctx, timeout=10)
            path = self.path
        else:
            conn = HTTPConnection(target_url.netloc)
            path = target_url.path + ("?" + target_url.query if target_url.query else "")

        try:

            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length) if content_length > 0 else None
            
            #print("connecting...")
            conn.connect()                      # TCP + TLS to the real server
            #print("connected, sending...")
            conn.request(method, path, body, headers=dict(self.headers))
            #print("waiting for response...")
            response = conn.getresponse()
            #print("status", response.status)
            data = response.read()
            #print("read", len(data), "bytes")
            
            print(body)
            
            shown = data
            if response.getheader("Content-Encoding") == "gzip":
                shown = gzip.decompress(data)
            print(shown.decode("utf-8", errors="replace")[:2000])

            skip = {"transfer-encoding", "content-length", "connection", "keep-alive"}

            self.send_response_only(response.status, response.reason)
            for header, value in response.getheaders():
                if header.lower() not in skip:
                    self.send_header(header, value)

            self.send_header("Content-Length", str(len(data)))
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(data)
        
        except Exception as e:
            self.send_error(500, str(e))

        finally:
            conn.close()


if __name__ == "__main__":
    with socketserver.ThreadingTCPServer((proxy_host, proxy_port), ProxyHandler) as proxy_server:

        print(f"Proxy server started at http://{proxy_host}:{proxy_port}")

        proxy_server.serve_forever()
