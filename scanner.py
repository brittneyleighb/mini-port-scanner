import socket
import sys
import threading
import time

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

open_ports = []
lock = threading.Lock()


def scan_port(host, port, service):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((host, port))
        sock.close()

	if result == 0:
	    with lock:
		open_ports.append((port, service))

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
    threads = []

    print("=" * 40)
    print("Mini Port Scanner")
    print("=" * 40)
    print(f"Scanning {host}\n")

    start_time = time.time()

    for port, service in COMMON_PORTS.items():
        thread = threading.Thread(target=scan_port, args=(host, port, service))
	threads.append(thread)
	thread.start()

    for thread in threads:
	thread.join()

    if open_ports:
	for port, service in sorted(open_ports):
		print(f"[OPEN] Port {port:<5} {service}")

    else:
	print("No open common ports found.")

    end_time = time.time()
    print(f"\nScan completed in {end_time - start_time:.2f seconds.")


if __name__ == "__main__":
    main()
