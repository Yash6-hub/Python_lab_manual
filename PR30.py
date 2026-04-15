
print("\n--- Practical 30: RESTful API - Pagination with Filtering ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import urllib.parse

# Sample data (like database records)
data = [
    {"id": 1, "name": "Amit"},
    {"id": 2, "name": "Rahul"},
    {"id": 3, "name": "Sneha"},
    {"id": 4, "name": "John"},
    {"id": 5, "name": "Riya"},
    {"id": 6, "name": "Karan"},
    {"id": 7, "name": "Pooja"},
    {"id": 8, "name": "Vikram"},
    {"id": 9, "name": "Anjali"},
    {"id": 10, "name": "Neha"}
]

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path.startswith("/users"):

            # Parse query parameters
            query = urllib.parse.urlparse(self.path).query
            params = urllib.parse.parse_qs(query)

            page = int(params.get("page", [1])[0])
            limit = int(params.get("limit", [3])[0])

            # Pagination logic
            start = (page - 1) * limit
            end = start + limit

            paginated_data = data[start:end]

            response = {
                "page": page,
                "limit": limit,
                "total_records": len(data),
                "data": paginated_data
            }

            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(response).encode())

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("Pagination API running at http://localhost:8000")
server.serve_forever()