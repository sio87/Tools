# NGL Bomber CLI

A red-and-green Python CLI built purely for the edgy terminal aesthetic. Features a custom framed ASCII banner, Unicode box-drawing layouts, and clean `SUCCESS` / `ERROR` status readouts.

> ⚠️ **Educational use only.** Only scan systems you own or have **explicit written permission** to test. Unauthorized port scanning may violate computer misuse laws in your country (for example, the Philippines' Cybercrime Prevention Act, the US CFAA, or the UK Computer Misuse Act) and your ISP's terms of service. The author takes no responsibility for misuse.
---

## Features

- **Edgy Terminal UI:** Red-and-green ANSI color scheme with Unicode box-drawing borders and tree connectors.
- **Custom ASCII Banner:** Framed header (`BY SIO 87`) ready out of the box.
- **Cross-Platform Color Rendering:** Auto-enables ANSI escape codes on Windows (`os.system("")`) alongside Linux and macOS terminals.
- **Clean Status Logs:** Replaces raw HTTP codes with bold `SUCCESS` and `ERROR` tags.

---

## Requirements

- **Python 3.10+**
- **`requests`**

---

## Setup & Run

1. Install `requests`:
   ```bash
   pip install requests
