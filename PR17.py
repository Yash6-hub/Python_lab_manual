print("\n--- Practical 17: User Registration & Login ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse

users = {}   # store users

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        # Home Page
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"""
            <h1>Home Page</h1>
            <a href='/register'>Register</a><br><br>
            <a href='/login'>Login</a>
            """)

        # Register Page
        elif self.path == "/register":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"""
            <h2>Register</h2>
            <form method='POST' action='/register'>
            Username: <input name='username'><br><br>
            Password: <input type='password' name='password'><br><br>
            <input type='submit' value='Register'>
            </form>
            """)

        # Login Page
        elif self.path == "/login":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"""
            <h2>Login</h2>
            <form method='POST' action='/login'>
            Username: <input name='username'><br><br>
            Password: <input type='password' name='password'><br><br>
            <input type='submit' value='Login'>
            </form>
            """)

    def do_POST(self):
        length = int(self.headers['Content-Length'])
        data = self.rfile.read(length).decode()
        data = urllib.parse.parse_qs(data)

        username = data["username"][0]
        password = data["password"][0]

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        # Register Logic
        if self.path == "/register":
            users[username] = password
            self.wfile.write(b"<h2>Registered Successfully</h2><a href='/'>Go Home</a>")

        # Login Logic
        elif self.path == "/login":
            if username in users and users[username] == password:
                self.wfile.write(b"<h2>Login Successful</h2>")
            else:
                self.wfile.write(b"<h2>Login Failed</h2>")

# Run Server
server = HTTPServer(("localhost", 8000), MyHandler)
print("Server running at http://localhost:8000")
server.serve_forever()