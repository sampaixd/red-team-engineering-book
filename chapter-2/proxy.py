import http.server
import socketserver
from http.client import HTTPConnection
from urllib.parse import urlparse

proxy_host = "localhost"
proxy_port = 8080
# TODO implement TLS support for proxy
class ProxyHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.handle_request("GET")

    def do_POST(self):
        self.handle_request("POST")
    
    def do_REQUEST(self):
        self.handle_request("REQUEST")

    def handle_request(self, method):
        print(f"Recieved {method} request from {self.client_address[0]} for URL: {self.path}")

        # fingerprint for the proxy
        self.headers.add_header("X-Modified-By", "SimpleProxy")

        target_url = urlparse(self.path)

        conn = HTTPConnection(target_url.netloc)

        try:
            content_length = int(self.headers.get("Content-Length", 0))

            body = self.rfile.read(content_length) if content_length > 0 else None
            print(body)
            conn.request(method, target_url.path, body, headers=dict(self.headers))
            response = conn.getresponse()

            data = response.read()
            print(data)

            self.send_response(response.status)
            for header, value in response.getheaders():
                self.send_header(header, value)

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
