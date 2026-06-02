#!/usr/bin/python3

import socket
import sys

if len(sys.argv) != 4:
    print("Usage: python3 port_scanner.py TARGET START_PORT END_PORT")
    sys.exit()

target = socket.gethostbyname(sys.argv[1])
start_port = int(sys.argv[2])
end_port = int(sys.argv[3])

print(f"Scanning target {target}")

for port in range(start_port, end_port + 1):

    print(f"Scanning port {port}")

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))

    print(f"Result: {result}")

    if result == 0:
        print(f"Port {port} is OPEN")
    else:
        print(f"Port {port} is CLOSED")

    s.close()
