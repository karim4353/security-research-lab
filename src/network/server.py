# Safe server code 
import socket
import ssl
import threading

class SafeServer:
    def __init__(self, host="0.0.0.0", port=4444, certfile="server.crt", keyfile="server.key"):
        self.host = host
        self.port = port
        self.context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        self.context.load_cert_chain(certfile=certfile, keyfile=keyfile)  # Assume generated in lab

    def handle_client(self, conn):
        try:
            data = conn.recv(4096)
            print("Received data:", data.decode('utf-8'))
        except Exception as e:
            print(f"Error handling client: {e}")
        finally:
            conn.close()

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.bind((self.host, self.port))
            sock.listen(5)
            print(f"Listening on {self.host}:{self.port}")
            while True:
                client_sock, addr = sock.accept()
                ssl_conn = self.context.wrap_socket(client_sock, server_side=True)
                threading.Thread(target=self.handle_client, args=(ssl_conn,), daemon=True).start()

if __name__ == "__main__":
    server = SafeServer()
    server.start()
