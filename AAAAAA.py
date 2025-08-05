from http.server import BaseHTTPRequestHandler, HTTPServer
from openai import OpenAI

client = None

def setClient(apikey):
    global client
    client = OpenAI(
        api_key=apikey,
        base_url='https://bothub.chat/api/v2/openai/v1'
    )

def ask(query):
    global client
    chat_completion = client.chat.completions.create(
        messages=[
            {
                'role': 'user',
                'content': f"{query}",
            }
        ],
        model='gpt-4.1',

    )
    return chat_completion.choices[0].message.content

class SimpleHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers['Content-Length'])
        rawdata = self.rfile.read(length)
        try:
            data = rawdata.decode('utf-8')
        except UnicodeDecodeError:
            data = rawdata.decode('latin1')
        print("Received:", data)
        text,api = data.split("|")
        
        setClient(api)
        
        response = ask(text)
        self.send_response(200)
        self.send_header('Content-type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(response.encode('utf-8'))

httpd = HTTPServer(('0.0.0.0', 8080), SimpleHandler)
print("Listening on port 8080")
httpd.serve_forever()
