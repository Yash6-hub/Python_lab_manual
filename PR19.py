print("\n--- Practical 19: Display Database Data ---")
from http.server import BaseHTTPRequestHandler, HTTPServer
import sqlite3

# Create database and table
conn = sqlite3.connect("students.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER, name TEXT, marks INTEGER)")

# Insert sample data
cursor.execute("INSERT INTO students VALUES (1, 'Amit', 85)")
cursor.execute("INSERT INTO students VALUES (2, 'Rahul', 90)")
cursor.execute("INSERT INTO students VALUES (3, 'Sneha', 88)")
conn.commit()
conn.close()

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()

        conn.close()

        # Create HTML table
        table = "<table border='1' align='center'>"
        table += "<tr><th>ID</th><th>Name</th><th>Marks</th></tr>"

        for row in rows:
            table += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td></tr>"

        table += "</table>"

        # Send response
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        html = f"""
        <html>
        <body style='text-align:center; font-family:Arial;'>
            <h2>Student Data</h2>
            {table}
        </body>
        </html>
        """

        self.wfile.write(html.encode())

# Run server
server = HTTPServer(("localhost", 8000), MyHandler)
print("Server running at http://localhost:8000")
server.serve_forever()