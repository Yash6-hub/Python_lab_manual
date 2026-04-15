sprint("\n--- Practical 24: Authentication & Authorization ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse

# Simple user database (username: password)
users = {
    "admin": "1234",
    "student": "pass"
}

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            self.show_login()

        elif self.path == "/dashboard":
            self.show_dashboard()

    def do_POST(self):
        length = int(self.headers['Content-Length'])
        data = self.rfile.read(length).decode()
        data = urllib.parse.parse_qs(data)

        username = data.get("username", [""])[0]
        password = data.get("password", [""])[0]

        if self.path == "/login":

            # AUTHENTICATION
            if username in users and users[username] == password:

                # Authorization success → allow access
                self.send_response(303)
                self.send_header("Location", "/dashboard")
                self.end_headers()

            else:
                self.send_response(200)
                self.send_header("Content-type", "text/html")
                self.end_headers()
                self.wfile.write(b"""
                    <h2>Login Failed</h2>
                    <a href='/'>Try Again</a>
                """)

    def show_login(self):
        html = """
        <html>
        <body style='text-align:center; font-family:Arial;'>
            <h2>User Login</h2>

            <form method='POST' action='/login'>
                Username: <input name='username'><br><br>
                Password: <input type='password' name='password'><br><br>
                <input type='submit' value='Login'>
            </form>
        </body>
        </html>
        """
        self.respond(html)

    def show_dashboard(self):
        html = """
        <html>
        <body style='text-align:center; font-family:Arial;'>
            <h1>Dashboard</h1>
            <p>Welcome! You are authenticated and authorized.</p>
        </body>
        </html>
        """
        self.respond(html)

    def respond(self, html):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("Server running at http://localhost:8000")
server.serve_forever()