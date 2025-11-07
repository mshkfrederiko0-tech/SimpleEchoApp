import socket

HOST = '127.0.0.1'
PORT = 65432

def start_client():
    """Подключается к серверу и отправляет сообщение."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        try:
            client_socket.connect((HOST, PORT))
            print(f"Подключено к серверу {HOST}:{PORT}")
        except ConnectionRefusedError:
            print("Ошибка: сервер недоступен. Убедитесь, что сервер запущен.")
            return
        except Exception as e:
            print(f"Ошибка при подключении: {e}")
            return

        while True:
            message = input("Введите сообщение (или 'exit' для выхода): ")
            if message.lower() == 'exit':
                print("Отключение от сервера...")
                break
            try:
                client_socket.sendall(message.encode('utf-8'))
                data = client_socket.recv(1024)
                print("Ответ сервера:", data.decode('utf-8'))
            except Exception as e:
                print(f"Ошибка при передаче данных: {e}")
                break

if __name__ == "__main__":
    start_client()
