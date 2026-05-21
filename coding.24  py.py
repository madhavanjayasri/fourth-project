import socket


def whois_lookup(domain_name):
    """Performs a raw WHOIS query using a TCP socket connection."""
    whois_server = "whois.verisign-grs.com"
    port = 43

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(5.0)
        s.connect((whois_server, port))

        query = f"{domain_name}\r\n"
        s.sendall(query.encode("utf-8"))

        response = b""
        while True:
            data = s.recv(4096)
            if not data:
                break
            response += data

        s.close()
        return response.decode("utf-8", errors="ignore")

    except socket.timeout:
        return "[!] Error: Connection to WHOIS server timed out."
    except Exception as e:
        return f"[!] Network Error encountered: {str(e)}"


def parse_basic_info(raw_data):
    """Filters out clutter and prints key tracking lines from raw text data."""
    keywords = [
        "Domain Name:",
        "Registrar:",
        "Creation Date:",
        "Registry Expiry Date:",
        "Updated Date:",
        "WHOIS Server:",
    ]

    print("\n" + "=" * 50)
    print("           KEY REGISTRATION INFO")
    print("=" * 50)

    found_any = False
    for line in raw_data.splitlines():
        line = line.strip()
        if any(line.lower().startswith(kw.lower()) for kw in keywords):
            print(line)
            found_any = True

    if not found_any:
        print("[*] No standard summary tags detected. Check raw report below.")


def main():
    print("=" * 50)
    print("              WHOIS LOOKUP TOOL")
    print("=" * 50)

    target_domain = input("Enter domain name (e.g., google.com): ").strip()

    if not target_domain:
        print("[!] Input cannot be blank.")
        return

    print(f"\n[*] Querying server registry for: {target_domain}...")
    raw_result = whois_lookup(target_domain)

    parse_basic_info(raw_result)

    view_all = input("\nDo you want to print the complete raw WHOIS report? (y/n): ").strip().lower()
    if view_all == "y":
        print("\n" + "-" * 60)
        print(raw_result)
        print("-" * 60)


if __name__ == "__main__":
    main()
