
print("\n--- Practical 21: Template Engine (Jinja2) ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
from string import Template

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        # Template HTML
        html_template = Template("""
        <html>
        <body style='text-align:center; font-family:Arial;'>
            <h1>Welcome, $name!</h1>
            <p>This page is generated using a template engine.</p>
        </body>
        </html>
        """)

        # Dynamic data
        name = "Student"

        # Substitute value into template
        html_content = html_template.substitute(name=name)

        self.wfile.write(html_content.encode())

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("Server running at http://localhost:8000")
server.serve_forever()