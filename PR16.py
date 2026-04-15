print("\n--- Practical 16: Simple Web Server ---")
# Import required modules
from http.server import BaseHTTPRequestHandler, HTTPServer

# Define request handler
class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Send response status code
        self.send_response(200)

        # Send headers
        self.send_header("Content-type", "text/html")
        self.end_headers()

        # HTML content (static page)
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Simple Python Web Server</title>
            <style>
                body {
                    font-family: Arial;
                    text-align: center;
                    background-color: #f4f4f4;
                }
                h1 {
                    color: #2c3e50;
                }
                p {
                    font-size: 18px;
                }
            </style>
        </head>
        <body>
            <h1>Welcome to My Web Server</h1>
            <p>This is a static HTML page served using Python (Single File).</p>
        </body>
        </html>
        """

        # Send HTML response
        self.wfile.write(html_content.encode("utf-8"))

# Define server details
PORT = 8000
server = HTTPServer(("localhost", PORT), MyHandler)

# Start server
print("Server running at http://localhost:8000")
server.serve_forever()