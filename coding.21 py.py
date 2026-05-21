import socket
import sys
from datetime import datetime

# Define the target (You can use 'localhost', '127.0.0.1', or any target IP)
TARGET = "127.0.0.1"

# List of common standard ports to scan
PORTS_TO_SCAN = [21, 22, 23, 25, 53, 80, 110, 135, 139, 443, 445, 1433, 3306, 3389, 8080]

def scan_ports(target, ports):
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"\n[!] Error: Hostname '{target}' could not be resolved.")
        sys.exit()

    print("-" * 50)
    print(f"Scanning Target : {target_ip}")
    print(f"Time Started    : {str(datetime.now().strftime('%Y-%m-%d %H:%M:%S'))}")
    print("-" * 50)

    open_ports = 0

    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        s.settimeout(1.0)
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"[+] Port {port:5} : OPEN")
            open_ports += 1
        else:
            pass
            
        s.close()

    print("-" * 50)
    print(f"Scan Finished. Found {open_ports} open ports.")
    print("-" * 50)

if __name__ == "__main__":
    scan_ports(TARGET, PORTS_TO_SCAN)
