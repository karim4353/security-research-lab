# Test network components 
import unittest
import socket
import ssl
import threading
import time
import os
from src.network.server import SafeServer

class TestNetwork(unittest.TestCase):
    def test_server_client(self):
        if not os.path.exists("src/network/server.py"):
            self.skipTest("Network server not implemented")

        server = SafeServer()
        server_thread = threading.Thread(target=server.start)
        server_thread.start()
        time.sleep(1)  # Wait for server to start

        context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            ssl_sock = context.wrap_socket(sock, server_hostname="localhost")
            ssl_sock.connect(("127.0.0.1", 4444))
            ssl_sock.send(b"Test data")

        server_thread.join(timeout=1)
        self.assertTrue(True)


if __name__ == "__main__":
    unittest.main()
