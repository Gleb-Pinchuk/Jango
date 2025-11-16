from http.server import HTTPServer, BaseHTTPRequestHandler
import os


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        file_path = 'contacts.html'

        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                html_content = f.read()

            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()

            self.wfile.write(html_content.encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b'<h1>404: File not found</h1>')


if __name__ == '__main__':
    server = HTTPServer(('localhost', 8080), RequestHandler)
    print("Сервер запущен на http://localhost:8080")
    server.serve_forever()
