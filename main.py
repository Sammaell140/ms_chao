from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        responses = {
            "/chao": b"chao",
            "/live": b"ok",
        }

        body = responses.get(self.path)

        if body is None:
            self.send_response(404)
            body = b"not found"
        else:
            self.send_response(200)

        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)
    print("ms_chao escuchando en el puerto 8000", flush=True)
    server.serve_forever()