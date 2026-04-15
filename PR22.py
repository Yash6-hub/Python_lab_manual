
print("\n--- Practical 22: AJAX Requests ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            html = """
            <html>
            <head>
                <script>
                    function sendData() {
                        var name = document.getElementById("name").value;

                        var xhr = new XMLHttpRequest();
                        xhr.open("GET", "/process?name=" + name, true);

                        xhr.onreadystatechange = function () {
                            if (xhr.readyState == 4 && xhr.status == 200) {
                                document.getElementById("result").innerHTML = xhr.responseText;
                            }
                        };

                        xhr.send();
                    }
                </script>
            </head>

            <body style="text-align:center; font-family:Arial;">
                <h2>AJAX Example</h2>

                <input type="text" id="name" placeholder="Enter name">
                <button onclick="sendData()">Submit</button>

                <h3 id="result"></h3>
            </body>
            </html>
            """

            self.wfile.write(html.encode())

        elif "/process" in self.path:
            query = urllib.parse.urlparse(self.path).query
            params = urllib.parse.parse_qs(query)
            name = params.get("name", [""])[0]

            response = f"Hello {name}, data received without page reload!"
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(response.encode())

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("Server running at http://localhost:8000")
server.serve_forever()