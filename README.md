---

# COSC3106 In-Class Programming Template Code (Python Version)

Starter code for Python Programming Studio.

## Folders

```bash
├── server.py                    - Main Python web server
├── /templates                   - HTML templates
│     ├── base.html              - Base layout template
│     └── *.html                 - Other page templates
├── /static                      - Static web assets (if used)
│     ├── css                    - CSS style-sheets
│     └── images                 - Image files
├── /database                    - Folder to store SQLite database files (*.db)
└── README.md                    - This file ;)
```

## Libraries Used

This project uses only Python’s standard library (no external frameworks):

* `http.server` – `BaseHTTPRequestHandler`, `HTTPServer` (built-in HTTP server)
* `sqlite3` – SQLite database access
* `os` – File and path handling
* `urllib.parse` – URL parsing and query string handling

No third-party packages or `requirements.txt` are required.

## Running the Code

1. Open this project in VS Code.
2. Ensure you have Python 3 installed and selected in VS Code.
3. To run:
   - Open `server.py` and click “Run” above the `if __name__ == "__main__":` block, **or**
   - From a terminal in the project folder:
     ```bash
     python server.py
     ```
4. Once the server is running, open your browser and go to:

   `http://localhost:7001`

(If the port is different in `server.py`, use that port instead.)

## Important Notes

1. ONLY modify the files you are instructed or allowed to change. The project layout is set up so our “big software project” works correctly.
2. DO NOT move `server.py` from the project root.
3. DO NOT move HTML templates out of the `templates` folder. The server code expects them to be in this location.
4. If you add CSS or images, place them under `static/` (for example, `static/css` and `static/images`).


Copyright RMIT University (c) 2024

---