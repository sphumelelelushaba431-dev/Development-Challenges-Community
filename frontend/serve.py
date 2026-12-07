"""Serve the frontend and proxy API requests to the local Flask backend."""
from http import HTTPStatus
from http.client import HTTPConnection, HTTPException
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


FRONTEND_DIR = Path(__file__).resolve().parent
HOP_BY_HOP_HEADERS = {
    "connection",
    "keep-alive",
    "proxy-authenticate",
    "proxy-authorization",
    "te",
    "trailer",
    "transfer-encoding",
    "upgrade",
}


class FrontendHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND_DIR), **kwargs)

    def _proxy_api(self):
        if not (self.path == "/api" or self.path.startswith("/api/")):
            return False

        connection = HTTPConnection("127.0.0.1", 5000, timeout=60)
        headers = {
            key: value
            for key, value in self.headers.items()
            if key.lower() not in HOP_BY_HOP_HEADERS and key.lower() != "host"
        }
        body = self.rfile.read(int(self.headers.get("Content-Length", "0")))

        try:
            connection.request(self.command, self.path, body=body, headers=headers)
            response = connection.getresponse()
            self.send_response(response.status, response.reason)
            for key, value in response.getheaders():
                if key.lower() not in HOP_BY_HOP_HEADERS:
                    self.send_header(key, value)
            self.end_headers()
            self.wfile.write(response.read())
        except (OSError, HTTPException) as error:
            self.log_error("API proxy failed: %s", error)
            self.send_error(HTTPStatus.BAD_GATEWAY, "Backend unavailable")
        finally:
            connection.close()
        return True

    def do_GET(self):
        if not self._proxy_api():
            super().do_GET()

    def do_HEAD(self):
        if not self._proxy_api():
            super().do_HEAD()

    def do_POST(self):
        if not self._proxy_api():
            self.send_error(HTTPStatus.NOT_FOUND)

    def do_PUT(self):
        if not self._proxy_api():
            self.send_error(HTTPStatus.NOT_FOUND)

    def do_DELETE(self):
        if not self._proxy_api():
            self.send_error(HTTPStatus.NOT_FOUND)

    def do_OPTIONS(self):
        if not self._proxy_api():
            self.send_error(HTTPStatus.NOT_FOUND)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 3000), FrontendHandler)
    print("Frontend available on port 3000; proxying /api to 127.0.0.1:5000")
    server.serve_forever()
