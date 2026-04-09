#!/usr/bin/env python3
"""
basecamp local server
run: python3 server.py
open: http://localhost:8080
"""

import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

class BasecampHandler(SimpleHTTPRequestHandler):

    def log_message(self, format, *args):
        # clean log output
        print(f"  {args[0]} {args[1]}")

    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False, indent=2).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', len(body))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(body)

    def send_error_json(self, msg, status=400):
        self.send_json({'error': msg}, status)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        # API: /api/data/<filename>
        if path.startswith('/api/data/'):
            filename = path[len('/api/data/'):]
            if not filename.endswith('.json'):
                filename += '.json'
            filepath = os.path.join(DATA_DIR, filename)
            if not os.path.exists(filepath):
                self.send_error_json(f'{filename} not found', 404)
                return
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            self.send_json(data)
            return

        # serve static files
        super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        # API: /api/data/<filename>
        if path.startswith('/api/data/'):
            filename = path[len('/api/data/'):]
            if not filename.endswith('.json'):
                filename += '.json'

            # only allow known files
            allowed = {'profile.json', 'history.json', 'cycles.json', 'log.json'}
            if filename not in allowed:
                self.send_error_json('not allowed', 403)
                return

            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            try:
                data = json.loads(body.decode('utf-8'))
            except json.JSONDecodeError:
                self.send_error_json('invalid JSON')
                return

            filepath = os.path.join(DATA_DIR, filename)
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

            self.send_json({'ok': True})
            return

        self.send_error_json('not found', 404)


if __name__ == '__main__':
    port = 8080
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    server = HTTPServer(('localhost', port), BasecampHandler)
    print(f"\n  basecamp server running")
    print(f"  → http://localhost:{port}\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  server stopped")
