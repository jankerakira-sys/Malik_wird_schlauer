from http.server import HTTPServer, SimpleHTTPRequestHandler
from functools import partial

handler = partial(SimpleHTTPRequestHandler, directory="public")
server = HTTPServer(("0.0.0.0", 8000), handler)
print("Läuft auf Port 8000")
server.serve_forever()  