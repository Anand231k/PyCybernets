import socket

class NetworkScanner:
    def scan_ports(self, host, ports=[21, 22, 80, 443, 445]):
        open_ports = [] 
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)  # wait max 1 second
                result = sock.connect_ex((host, port))
                if result == 0:
                    open_ports.append(port)
                sock.close()
            except Exception:
                pass
        return open_ports
