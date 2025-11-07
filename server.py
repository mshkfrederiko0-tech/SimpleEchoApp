import socket

HOST = '127.0.0.1'   # локальный хост
PORT = 65432         # порт для прослушивания

def start_server():
    """Запускает сервер, который принимает сообщения и возвращает их в верхнем регистре."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        try:
            server_socket.bind((HOST, PORT))
            server_socket.listen()
            print(f"Сервер запущен на {HOST}:{PORT}")
        except socket.error as e:
            print(f"Ошибка при запуске сервера: {e}")
            return

        while True:
            try:
                conn, addr = server_socket.accept()
                with conn:
                    print(f"Подключен клиент: {addr}")
                    while True:
                        data = conn.recv(1024)
                        if not data:
                            print("Клиент отключился.")
                            break
                        message = data.decode('utf-8')
                        print(f"Получено сообщение: {message}")
                        response = message.upper()
                        conn.sendall(response.encode('utf-8'))
            except ConnectionResetError:
                print("Клиент аварийно закрыл соединение.")
            except Exception as e:
                print(f"Ошибка во время обмена данными: {e}")

if __name__ == "__main__":
    start_server()
