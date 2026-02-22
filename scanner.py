import socket
from datetime import datetime


def scan_ports(target, start_port, end_port):
    open_ports = []

    print(f"\nScanning Target: {target}")
    print(f"Time Started: {datetime.now()}")
    print("-" * 50)

    for port in range(start_port, end_port + 1):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            socket.setdefaulttimeout(0.5)
            result = sock.connect_ex((target, port))

            if result == 0:
                service = get_service_name(port)
                print(f"[OPEN] Port {port} | Service: {service}")
                open_ports.append((port, service))

            sock.close()
        except:
            pass

    return open_ports


def get_service_name(port):
    try:
        return socket.getservbyport(port)
    except:
        return "Unknown"