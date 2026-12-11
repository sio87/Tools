# Simple TCP Port Scanner (Educational)

A minimal TCP port scanner written in Python, built to teach how network sockets work and how basic port scanning is done under the hood.

> ⚠️ **Educational use only.** Only scan systems you own or have **explicit written permission** to test. Unauthorized port scanning may violate computer misuse laws in your country (for example, the Philippines' Cybercrime Prevention Act, the US CFAA, or the UK Computer Misuse Act) and your ISP's terms of service. The author takes no responsibility for misuse.

---

## Table of Contents

- [What You'll Learn](#what-youll-learn)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Code Walkthrough](#code-walkthrough)
- [Known Limitations](#known-limitations)
- [Learning Exercises](#learning-exercises)
- [Safe Practice Targets](#safe-practice-targets)
- [Defensive Perspective](#defensive-perspective)
- [Further Reading](#further-reading)
- [License](#license)

---

## What You'll Learn

- What a **port** is and why open ports matter in security
- How the **TCP three-way handshake** relates to port scanning
- Basic use of Python's `socket` module
- Validating IP addresses with the `IPy` library
- Resolving hostnames to IP addresses (DNS lookup)
- Why naive scanners are slow, and how to improve them

## Features

- Scan a single target or multiple targets (comma-separated)
- Accepts either an **IP address** or a **hostname/domain**
- Scans all TCP ports from **1 to 65535**
- Prints each open port as it is found

## Requirements

- Python 3.6+
- [`IPy`](https://pypi.org/project/IPy/) library

## Installation

```bash
# 1. Clone or download this project
git clone <your-repo-url>
cd <your-repo-folder>

# 2. (Recommended) create a virtual environment
python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# 3. Install the dependency
pip install IPy
```

## Usage

Save the script as `scanner.py`, then run:

```bash
python3 scanner.py
```

You will be prompted for targets:

```
[+] Enter target/s to scan (split multiple targets with ','): 127.0.0.1
```

**Multiple targets:**

```
[+] Enter target/s to scan (split multiple targets with ','): 127.0.0.1, scanme.nmap.org
```

**Example output:**

```
[# Scanning Target]---- 127.0.0.1
[+] Port 22 is open
[+] Port 8000 is open
```

## How It Works

A **TCP connect scan** simply tries to complete a full TCP connection to each port:

```
Scanner                         Target
   |  ---- SYN ------------->     |
   |  <--- SYN/ACK ----------     |   → Port is OPEN
   |  ---- ACK ------------->     |
```

| Target response | What it means | Scanner result |
|---|---|---|
| `SYN/ACK` | A service is listening | Port **open** |
| `RST` (reset) | Nothing is listening | Port **closed** |
| No response (timeout) | Firewall is likely dropping packets | Port **filtered** |

This script treats anything that is not a successful connection as "not open" and silently ignores it.

## Code Walkthrough

### `scan(target)`
Entry point for one target. Validates/resolves it, prints a header, then loops through ports 1–65535 calling `scan_port()`.

### `check_ip(ip)`
Uses `IPy.IP()` to check whether the input is already a valid IP address. If it raises a `ValueError`, the input is assumed to be a hostname and is resolved with `socket.gethostbyname()`.

```python
try:
    IP(ip)            # valid IP? keep it as is
    return ip
except ValueError:
    return socket.gethostbyname(ip)   # otherwise do a DNS lookup
```

### `scan_port(ipaddress, port)`
Creates a TCP socket, sets a **0.5 second timeout**, and tries to `connect()`. If the connection succeeds, the port is open. Any exception (refused, timed out, unreachable) is swallowed with `except: pass`.

### Main block
Reads user input, splits on commas for multiple targets, and calls `scan()` for each.

## Known Limitations

This is intentionally simple, so it has weaknesses worth understanding:

| Limitation | Why it matters |
|---|---|
| **Sequential scanning** | One port at a time. Filtered ports each cost up to 0.5s, so a full scan of a firewalled host can take hours. |
| **Sockets are never closed** | `sock.close()` is never called, which leaks file descriptors. Using `with socket.socket() as sock:` fixes this. |
| **Bare `except:`** | Hides every error, including real bugs and `Ctrl+C` (KeyboardInterrupt). Catch specific exceptions instead. |
| **TCP only** | UDP services (DNS, SNMP, etc.) are not detected. |
| **No service detection** | It reports a port as open but not what is running on it. |
| **No input validation** | Empty input or typos in hostnames raise unhandled errors (`socket.gaierror`). |
| **Very noisy** | A full connect scan is easy for firewalls and IDS to detect and log. |

## Learning Exercises

Try improving the scanner yourself, roughly in order of difficulty:

1. **Close sockets properly** using a `with` statement.
2. **Replace the bare `except`** with specific exceptions (`socket.timeout`, `ConnectionRefusedError`, `OSError`).
3. **Let the user pick a port range** (e.g. `1-1024`) instead of always scanning everything.
4. **Add `argparse`** for command-line arguments instead of `input()`.
5. **Show the service name** using `socket.getservbyport(port)`.
6. **Add multithreading** with `concurrent.futures.ThreadPoolExecutor` and measure the speedup.
7. **Grab banners**: after connecting, call `sock.recv(1024)` to read what the service says about itself.
8. **Save results** to a file (JSON or CSV) with timestamps.
9. **Try `asyncio`** for high-concurrency scanning and compare it with threads.
10. **Compare your results with Nmap** on the same lab machine and investigate any differences.

## Safe Practice Targets

Only scan targets that you own or that are explicitly meant for testing:

- `127.0.0.1` / `localhost` (your own machine)
- A virtual machine on your own network (e.g. Metasploitable, DVWA, or a VulnHub image in VirtualBox/VMware)
- [`scanme.nmap.org`](http://scanme.nmap.org) (provided by the Nmap project for light, polite testing; read their guidelines first)
- Legal training platforms such as TryHackMe or Hack The Box

## Defensive Perspective

Understanding scanning helps you defend against it:

- **Close or firewall unused ports.** The fewer open ports, the smaller the attack surface.
- **Monitor logs** for many connection attempts from one IP across many ports.
- **Use IDS/IPS tools** (Snort, Suricata, fail2ban) to detect and block scanning patterns.
- **Rate-limit** or drop suspicious connection bursts.
- **Keep exposed services patched**, since an open port is only a risk if the service behind it is vulnerable.

## Further Reading

- [Python `socket` documentation](https://docs.python.org/3/library/socket.html)
- [Nmap Reference Guide](https://nmap.org/book/man.html)
- [Nmap: TCP Connect Scan (`-sT`)](https://nmap.org/book/scan-methods-connect-scan.html)
- [IANA Service Name and Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)

## License

This project is licensed under the [MIT License](LICENSE). See the `LICENSE` file for details.

## Disclaimer

This tool is provided "as is" for learning purposes. You are solely responsible for how you use it. Always get permission before scanning any system you do not own.
