import socket
import sys

TARGET_HOST = "example.com"
TARGET_PORTS = [80, 22, 21, 25]  


def grab_banner(host, port):
    """Connects to a specific port and returns the service banner."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3.0)  

        s.connect((host, port))

        if port == 80:
            s.sendall(b"HEAD / HTTP/1.1\r\nHost: " + host.encode() + b"\r\n\r\n")

        banner = s.recv(1024)
        s.close()

        return banner.decode("utf-8", errors="ignore").strip()

    except socket.timeout:
        return "Connection timed out (No response received)."
    except Exception as e:
        return f"Could not connect ({str(e)})."


def main():
    print("-" * 60)
    print(f"Starting Banner Grabbing on Host: {TARGET_HOST}")
    print("-" * 60)

    for port in TARGET_PORTS:
        print(f"[*] Checking Port {port}...")
        banner_output = grab_banner(TARGET_HOST, port)

        if banner_output:
            formatted_output = banner_output.replace("\n", "\n    ")
            print(f"    [Banner]\n    {formatted_output}")
        print("-" * 60)


if __name__ == "__main__":
    main()
