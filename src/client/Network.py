from typing import Any
import socket, ssl, json

context = ssl.create_default_context()

class Network:
    def __init__(
            self,
            server_ip: str,
            server_port: int
        ):
        self.server_ip: str = server_ip
        self.server_port: int = server_port

        self.timeout_time: int = 5
        self.accepted_bytes: int = 1024

    def send(self, payload: dict[str, Any]) -> dict[str, Any] | None:

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout_time)
            sock.connect((self.server_ip, self.server_port))

            sock.sendall(json.dumps(payload).encode())

            pkg = sock.recv(self.accepted_bytes)

            sock.close()
        except TimeoutError:
            return None
        except OSError:
            return None
        finally:
            sock.close()

        return pkg