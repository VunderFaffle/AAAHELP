import socket

HOST = '0.0.0.0'  # слушать на всех интерфейсах
PORT = 13337      # любой свободный порт

print(f"Server listening on {HOST}:{PORT}")

while True:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(1)
        conn, addr = s.accept()
        print(f"Connection from {addr}")
        with conn:
            data = b''
            while True:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                data += chunk
                if b'\n' in chunk:  # конец сообщения — перевод строки
                    break
            try:
                request = data.decode("utf-8").strip()
                print(f"Received: {request}")
                # Здесь можешь делать что угодно (например, запрос к OpenAI)
                response = f"{request}\n"
            except Exception as e:
                response = f"Ошибка сервера: {e}\n"
            conn.sendall(response.encode("utf-8"))
