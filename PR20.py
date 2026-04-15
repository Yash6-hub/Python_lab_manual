print("\n--- Practical 20: Accept User Input & Process ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        # Show input form
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        html = """
        <html>
        <body style='text-align:center; font-family:Arial;'>
            <h2>Enter Your Name</h2>
            <form method='POST'>
                <input type='text' name='name'><br><br>
                <input type='submit' value='Submit'>
            </form>
        </body>
        </html>
        """
        self.wfile.write(html.encode())

    def do_POST(self):
        length = int(self.headers['Content-Length'])
        data = self.rfile.read(length).decode()
        data = urllib.parse.parse_qs(data)

        name = data["name"][0]

        # Process input (simple example)
        response = f"""
        <html>
        <body style='text-align:center; font-family:Arial;'>
            <h2>Hello, {name}!</h2>
            <p>Your data has been processed on server.</p>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(response.encode())

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("Server running at http://localhost:8000")
server.serve_forever()