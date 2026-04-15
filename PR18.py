print("\n--- Practical 18: File Upload & Download ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import cgi
import os

UPLOAD_FOLDER = "uploads"

# Create uploads folder if not exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            # Home page with upload form and file list
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            files = os.listdir(UPLOAD_FOLDER)
            file_links = ""
            for f in files:
                file_links += f"<li><a href='/download/{f}'>{f}</a></li>"

            html = f"""
            <html>
            <body style="text-align:center; font-family:Arial;">
                <h2>File Upload</h2>
                <form method='POST' enctype='multipart/form-data'>
                    <input type='file' name='file'><br><br>
                    <input type='submit' value='Upload'>
                </form>

                <h2>Download Files</h2>
                <ul>{file_links}</ul>
            </body>
            </html>
            """

            self.wfile.write(html.encode())

        elif self.path.startswith("/download/"):
            filename = self.path.split("/")[-1]
            filepath = os.path.join(UPLOAD_FOLDER, filename)

            if os.path.exists(filepath):
                self.send_response(200)
                self.send_header("Content-Disposition", f"attachment; filename={filename}")
                self.send_header("Content-type", "application/octet-stream")
                self.end_headers()

                with open(filepath, "rb") as f:
                    self.wfile.write(f.read())
            else:
                self.send_error(404, "File Not Found")

    def do_POST(self):
        form = cgi.FieldStorage(
            fp=self.rfile,
            headers=self.headers,
            environ={'REQUEST_METHOD': 'POST'}
        )

        file_item = form['file']

        if file_item.filename:
            filename = os.path.basename(file_item.filename)
            filepath = os.path.join(UPLOAD_FOLDER, filename)

            with open(filepath, "wb") as f:
                f.write(file_item.file.read())

        # Redirect back to home
        self.send_response(303)
        self.send_header('Location', '/')
        self.end_headers()

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("Server running at http://localhost:8000")
server.serve_forever()