import socket
import sys

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    5432: "PostgreSQL",
    8080: "HTTP-Alt"
}

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((host, port))
        sock.close()

        return result == 0

    except socket.gaierror:
        print("Could not resolve hostname.")
        sys.exit(1)


def main():
    if len(sys.argv) != 2:
        print("Usage: python scanner.py <host>")
        print("Example: python scanner.py scanme.nmap.org")
        sys.exit(1)

    host = sys.argv[1]

    print(f"Scanning {host}...\n")

    for port, service in COMMON_PORTS.items():
        if scan_port(host, port):
            print(f"[OPEN] Port {port} ({service})")

    print("\nScan complete.")


if __name__ == "__main__":
    main()
