from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class API(BaseHTTPRequestHandler):

    def do_GET(self):

        print("Requisição recebida:", self.path)

        if self.path == "/produtos":

            produtos = [
                {
                    "id": 1,
                    "nome": "Notebook",
                    "preco": 3500
                },
                {
                    "id": 2,
                    "nome": "Celular",
                    "preco": 1800
                }
            ]

            resposta = json.dumps(produtos)

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            self.wfile.write(resposta.encode())

        else:

            self.send_response(404)
            self.end_headers()

            self.wfile.write(b"Pagina nao encontrada")


servidor = HTTPServer(("localhost", 3000), API)

print("API funcionando em http://localhost:3000")

servidor.serve_forever()