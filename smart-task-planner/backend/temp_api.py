from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import sqlite3
import json

DB_PATH = 'smart_planner.db'
PORT = 8002

class Handler(BaseHTTPRequestHandler):
    def _set_headers(self, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != '/query':
            self._set_headers(404)
            self.wfile.write(json.dumps({'error': 'Not found'}).encode())
            return

        params = parse_qs(parsed.query)
        title = params.get('title', [''])[0]

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        if title:
            cursor.execute('SELECT * FROM goals WHERE title = ?', (title,))
        else:
            cursor.execute('SELECT * FROM goals')
        rows = cursor.fetchall()
        conn.close()

        # Map rows to dictionaries (best-effort; adapt if schema differs)
        results = []
        for row in rows:
            results.append({
                'id': row[0],
                'title': row[1],
                'description': row[2],
                'category': row[3],
                'priority': row[4],
                'progress': row[5],
                'status': row[6],
                'due_date': row[7],
                'ai_recommendations': json.loads(row[8]) if row[8] else [],
                'created_at': row[9] if len(row) > 9 else None,
                'updated_at': row[10] if len(row) > 10 else None,
            })

        self._set_headers(200)
        self.wfile.write(json.dumps({'count': len(results), 'results': results}, default=str).encode())

if __name__ == '__main__':
    print(f"Starting lightweight temp API on http://127.0.0.1:{PORT}/query?title=...\nDB: {DB_PATH}")
    server = HTTPServer(('127.0.0.1', PORT), Handler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nShutting down')
        server.server_close()
