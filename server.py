from http.server import BaseHTTPRequestHandler, HTTPServer
import sqlite3
import os
import urllib.parse

print("LOADING SERVER CODE")
DB_NAME = "database/Road_Accidents v2.0.db"

def render_page(page_title, content_html):
    """Load base.html and insert title and content."""
    with open("templates/base.html", "r", encoding="utf-8") as f:
        base = f.read()
    base = base.replace("{{PAGE_TITLE}}", page_title)
    base = base.replace("{{PAGE_CONTENT}}", content_html)
    return base

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path

        if path == "/":
            self.handle_simple_page("About", "templates/2_sample.html")
        elif path == "/2A":
            self.handle_simple_page("2A Page", "templates/2_A.html")
        elif path == "/2B":
            self.handle_simple_page("2B Page", "templates/2_B.html")
        elif path == "/3A":
            self.handle_accidents_page("3A Page", "templates/3_A.html")
        elif path == "/3B":
            self.handle_accidents_page("3B Page", "templates/3_B.html")
        elif path == "/4A":
            self.handle_explore_page("4A Page", "templates/4_A.html")
        elif path == "/4B":
            self.handle_explore_page("4B Page", "templates/4_B.html")
        elif path.startswith("/static/"):
            self.handle_static(path)
        else:
            self.send_error(404, "Not found")

    def handle_simple_page(self, title, template_path):
        with open(template_path, "r", encoding="utf-8") as f:
            content_html = f.read()
        full_html = render_page(title, content_html)
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(full_html.encode("utf-8"))

    def handle_accidents_page(self, title, template_path):
        # 1. Get data from database
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()
        cur.execute("SELECT accident_no, accident_date, accident_time FROM Accident LIMIT 10;")
        rows = cur.fetchall()
        conn.close()

        # 2. Build HTML table rows as a string
        table_rows_html = ""
        for row in rows:
            accident_no, accident_date, accident_time = row
            table_rows_html += f"""
            <tr>
                <td>{accident_no}</td>
                <td>{accident_date}</td>
                <td>{accident_time}</td>
            </tr>
            """

        # 3. Load the template and replace the placeholder
        with open(template_path, "r", encoding="utf-8") as f:
            html = f.read()

        html = html.replace("{{TABLE_ROWS}}", table_rows_html)
        # 4. Wrap with base.html
        full_html = render_page(title, html)

        # 5. Send response
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(full_html.encode("utf-8"))
    
    def handle_explore_page(self, title, template_path, parsed_path):
        # 1. Read form inputs from the URL (query string)
        query_params = urllib.parse.parse_qs(parsed_path.query)

        # Each value in query_params is a list, e.g. {"program": ["Computer Science"]}
        dir_name = query_params.get("name", [""])[0].strip()
        genre = query_params.get("type", [""])[0].strip()

        # 2. Build SQL query with optional filters
        sql = "SELECT m.mvtitle, d.dirname, m.YrMde, m.mvType FROM Movie m JOIN Director d ON m.dirNumb = d.dirNumb"
        conditions = []
        values = []

        if dir_name:
            conditions.append("d.DIRNAME LIKE ?")
            values.append("%" + dir_name + "%")  # contains text

        if genre:
            try:
                "#"
                conditions.append("m.MVTYPE LIKE ?")
                values.append("%" + genre + "%")
            except ValueError:
                # If user types something not a number, ignore injured filter
                pass

        if conditions:
            sql += " WHERE " + " AND ".join(conditions)

        # 3. Run the query
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()
        cur.execute(sql, values)
        rows = cur.fetchall()
        conn.close()

        # 4. Build table rows HTML
        table_rows_html = ""
        for movie_title, director, release_year, movie_type in rows:
            table_rows_html += f"""
            <tr>
                <td>{movie_title}</td>
                <td>{director}</td>
                <td>{release_year}</td>
                <td>{movie_type}</td>
            </tr>
            """

        # If no results, show a friendly message
        if not rows:
            table_rows_html = """
            <tr>
                <td colspan="4">No movies match your filter.</td>
            </tr>
            """
        # 5. Build a simple “You searched for …” summary
        if not dir_name and not genre:
            filter_summary = "Showing all movies (no filter applied)."
        else:
            parts = []
            if dir_name:
                parts.append(f"director contains \"{dir_name}\"")
            if genre:
                parts.append(f"genre contains \"{genre}\"")
            filter_summary = "You searched for: " + " and ".join(parts) + "."
        # 6. Load movies.html and insert the summary table rows
        with open(template_path, "r", encoding="utf-8") as f:
            filter_movies_template = f.read()
        movies_page_html = (
            filter_movies_template
            .replace("{{TABLE_ROWS}}", table_rows_html)
            .replace("{{FILTER_SUMMARY}}", filter_summary)
        )

        # 7. Wrap with base.html
        full_html = render_page(title, movies_page_html)

        # 8. Send response
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(full_html.encode("utf-8"))

    def handle_static(self, path):
        # e.g. /static/style.css
        file_path = path.lstrip("/")  # remove leading '/'
        if os.path.isfile(file_path):
            if file_path.endswith(".css"):
                content_type = "text/css"
            else:
                content_type = "application/octet-stream"

            with open(file_path, "rb") as f:
                content = f.read()

            self.send_response(200)
            self.send_header("Content-type", content_type)
            self.end_headers()
            self.wfile.write(content)
        else:
            self.send_error(404, "Static file not found")



def run():
    server_address = ("", 8000)  # localhost:8000
    httpd = HTTPServer(server_address, RequestHandler)
    print("Server running at http://localhost:8000")
    httpd.serve_forever()


if __name__ == "__main__":
    run()