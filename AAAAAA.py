from http.server import BaseHTTPRequestHandler, HTTPServer

class SimpleHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers['Content-Length'])
        rawdata = self.rfile.read(length)
        try:
            data = rawdata.decode('utf-8')
        except UnicodeDecodeError:
            data = rawdata.decode('latin1')
        print("Received:", data)
        response = "Эхо: " + data
        self.send_response(200)
        self.send_header('Content-type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(response.encode('utf-8'))

httpd = HTTPServer(('0.0.0.0', 8080), SimpleHandler)
print("Listening on port 8080")
httpd.serve_forever()
