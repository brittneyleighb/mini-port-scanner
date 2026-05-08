cat > README.md << 'EOF'
# Mini Port Scanner

A light Python port scanner to explore how computers communicate and how open ports are discovered.

## Features
- Scans common TCP ports
- Identifies open ports and services
- Uses threading for faster scans

## Technologies
- Python 3
- socket
- threading

## Usage
python3 scanner.py <host>

Example:
python3 scanner.py <host>

Example:
python3 scanner.py scanme.nmap.org

##  How It Works
The scanner tries to connect to each port.
If the connection succeeds, the port is open.

## Ethical Use
Only scan systems you own or have permission to test.

## Future Improvements
- Scan full port ranges
- Add CLI flags
- Export results

## What I Learned
- Basics of TCP connections
- How port scanning works
- How threading improves speed
EOF
