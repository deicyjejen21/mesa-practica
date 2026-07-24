from http.server import HTTPServer, BaseHTTPRequestHandler

class MiServidor(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain;charset=utf-8")
        self.end_headers()
        self.wfile.write("Estoy funcionando".encode("utf-8"))

servidor = HTTPServer(("localhost", 8080), MiServidor)
print("Servidor escuchando en http://localhost:8080")
servidor.serve_forever()