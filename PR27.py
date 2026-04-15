print("\n--- Practical 27: RESTful API - CRUD ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import urllib.parse

# In-memory database
items = [
    {"id": 1, "name": "Book"},
    {"id": 2, "name": "Pen"}
]

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/items":
            # READ
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(items).encode())

    def do_POST(self):
        if self.path == "/items":
            # CREATE
            length = int(self.headers['Content-Length'])
            data = self.rfile.read(length).decode()
            data = urllib.parse.parse_qs(data)

            new_item = {
                "id": len(items) + 1,
                "name": data["name"][0]
            }

            items.append(new_item)

            self.send_response(201)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(new_item).encode())

    def do_PUT(self):
        # UPDATE
        length = int(self.headers['Content-Length'])
        data = self.rfile.read(length).decode()
        data = urllib.parse.parse_qs(data)

        parsed_path = self.path.split("/")
        item_id = int(parsed_path[-1])

        for item in items:
            if item["id"] == item_id:
                item["name"] = data["name"][0]

        self.send_response(200)
        self.end_headers()

    def do_DELETE(self):
        # DELETE
        item_id = int(self.path.split("/")[-1])

        global items
        items = [item for item in items if item["id"] != item_id]

        self.send_response(200)
        self.end_headers()

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("CRUD API running at http://localhost:8000")
server.serve_forever()