print("\n--- Practical 25: Third-Party API Integration ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.request
import json

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            # Call third-party API
            url = "https://jsonplaceholder.typicode.com/posts"
            response = urllib.request.urlopen(url)
            data = json.loads(response.read())

            # Show first 5 posts
            output = "<h1>Posts from API</h1>"

            for post in data[:5]:
                output += f"<h3>{post['title']}</h3>"
                output += f"<p>{post['body']}</p><hr>"

            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(output.encode())

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("Server running at http://localhost:8000")
server.serve_forever()
