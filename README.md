# Mini Port Scanner

A lightweight Python port scanner built to explore basic networking, TCP connections, and ethical hacking fundamentals.

This project is intentionally simple. It is not meant to replace professional tools like Nmap. Instead, it helps explain what those tools are doing under the hood.

## Features

- Scans common TCP ports
- Reports open ports and their likely services
- Uses threading to scan multiple ports at the same time
- Shows total scan time
- Runs from the command line

## Technologies Used

- Python 3
- socket
- threading
- time
- sys

## Usage

```bash
python3 scanner.py <host>

