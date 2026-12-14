from src.server.PackageHandler import package_handler
from src.server import events
import socket, json

class Network:
    def __init__(self):

        self.receiver_ip = "127.0.0.1"
        self.receiver_port = 5002

        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((self.receiver_ip, self.receiver_port))
        self.server.listen()

        print(f"Server started with IP: {self.receiver_ip}:{self.receiver_port}")

    def start_server(self):

        try:
            while events.running:
                connection, address = self.server.accept()

                pkg = connection.recv(1024)
                if not pkg:
                    connection.close()
                    continue

                package_handler.handle_package(json.loads(pkg.decode()))
                connection.sendall(b"Server pinged!")

                connection.close()
        except events.CloseEvent:
            self.server.close()
        print("Server closed!")

network: Network = Network()