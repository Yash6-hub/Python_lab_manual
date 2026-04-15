
print("\n--- Practical 28: RESTful API - JWT Authentication ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import urllib.parse
import jwt
import time

SECRET_KEY = "mysecret"

users = {
    "admin": "1234"
}

class MyHandler(BaseHTTPRequestHandler):

    def do_POST(self):
        if self.path == "/login":
            length = int(self.headers['Content-Length'])
            data = self.rfile.read(length).decode()
            data = urllib.parse.parse_qs(data)

            username = data["username"][0]
            password = data["password"][0]

            if username in users and users[username] == password:
                token = jwt.encode(
                    {"user": username, "exp": time.time() + 600},
                    SECRET_KEY,
                    algorithm="HS256"
                )

                self.send_response(200)
                self.send_header("Content-type", "application/json")
                self.end_headers()

                self.wfile.write(json.dumps({"token": token}).encode())

            else:
                self.send_response(401)
                self.end_headers()

    def do_GET(self):
        if self.path == "/dashboard":

            auth = self.headers.get("Authorization")

            if not auth:
                self.send_response(401)
                self.end_headers()
                return

            token = auth.split(" ")[1]

            try:
                decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])

                self.send_response(200)
                self.send_header("Content-type", "text/html")
                self.end_headers()

                self.wfile.write(f"""
                <h1>Welcome {decoded['user']}</h1>
                <p>JWT Authentication Successful</p>
                """.encode())

            except:
                self.send_response(403)
                self.end_headers()

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("JWT API running at http://localhost:8000")
server.serve_forever()