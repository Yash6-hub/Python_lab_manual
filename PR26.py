
print("\n--- Practical 26: RESTful API - List Users ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/users":

            users = [
                {"id": 1, "name": "Amit"},
                {"id": 2, "name": "Rahul"},
                {"id": 3, "name": "Sneha"}
            ]

            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(users).encode())

        else:
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            self.wfile.write(b"<h2>Go to /users to see JSON data</h2>")

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("Server running at http://localhost:8000")
server.serve_forever()
