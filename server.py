import http.server
import socketserver
import urllib.parse
import os

PORT = 8000
TARGET_PATH = "/letter-verify/NjVmMjQ3OTExMjAwZGRiYTIwZTliNjNm.NmE1MjMyMjdmNGY4NWU1OTc3YjAwZTgw"

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/":
            self.send_response(302)
            self.send_header("Location", TARGET_PATH)
            self.end_headers()
            return
        if parsed.path == TARGET_PATH:
            self.path = "/index.html"
        return super().do_GET()

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Serving at http://localhost:{PORT}{TARGET_PATH}")
        httpd.serve_forever()
