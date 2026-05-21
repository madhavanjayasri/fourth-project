import queue
import socket
import sys
import threading
from datetime import datetime

TARGET = "127.0.0.1"

PORTS_TO_SCAN = range(1, 1025)

NUMBER_OF_THREADS = 100
port_queue = queue.Queue()


def scan_port(target_ip, port):
    """Attempts a socket TCP connection to check if a port is open."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.5)
        result = s.connect_ex((target_ip, port))
        if result == 0:
            print(f"[+] Port {port:<5} : OPEN")

        s.close()
    except Exception:
        pass


def worker(target_ip):
    """Worker thread that pulls ports from the queue until it is empty."""
    while not port_queue.empty():
        try:
            port = port_queue.get_nowait()
            scan_port(target_ip, port)
            port_queue.task_done()
        except queue.Empty:
            break


def main():
    try:
        target_ip = socket.gethostbyname(TARGET)
    except socket.gaierror:
        print(f"\n[!] Error: Hostname '{TARGET}' could not be resolved.")
        sys.exit()

    print("-" * 50)
    print(f"Multi-Threaded Scan Target : {target_ip}")
    print(f"Active Thread Pool         : {NUMBER_OF_THREADS}")
    print(f"Time Started               : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)

    for port in PORTS_TO_SCAN:
        port_queue.put(port)

    thread_list = []
    for _ in range(NUMBER_OF_THREADS):
        t = threading.Thread(target=worker, args=(target_ip,))
        thread_list.append(t)
        t.start()

    for t in thread_list:
        t.join()

    print("-" * 50)
    print("Scan completed successfully.")
    print("-" * 50)


if __name__ == "__main__":
    main()
