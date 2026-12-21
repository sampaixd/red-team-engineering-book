# TODO challenges from author - handle multiple sessions, POST support, additional protocols (raw tcp and udp) 

import logging
from http.server import SimpleHTTPRequestHandler, HTTPServer
import threading
import urllib.parse

class NoLogRequestHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass 
    
    logging.basicConfig(level=logging.ERROR)


class MyRequestHandler(NoLogRequestHandler):
    def do_GET(self):
        global user_input
        query_params = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        data_param = query_params.get('data', [''])[0]

        if data_param != "":
            print(f"\nData parameter recieved: {data_param}")

        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()

        self.wfile.write(bytes(user_input, 'utf-8'))

        user_input = ''


def get_user_input():
    global user_input
    while True:
        user_input = input("Command (type exit to stop)")
        if user_input.lower() == "exit":
            break

if __name__ == "__main__":
    try:
        port = 9001
        server_address = ('', port)
        user_input = ''

        httpd = HTTPServer(server_address, MyRequestHandler)

        server_thread = threading.Thread(target=httpd.serve_forever)
        server_thread.start()

        get_user_input()

        httpd.shutdown()
        httpd.server_close()

        print("Server stopped")
    except KeyboardInterrupt:
        httpd.shutdown()
        httpd.server_close()
        print("\nServer stopped.")

