import os
import time
import uuid
import requests

os.system("")  # Enables ANSI colors in Windows terminals

RED = "\033[91m"
DARK_RED = "\033[31m"
GREEN = "\033[92m"
DARK_GREEN = "\033[32m"
WHITE = "\033[97m"
GRAY = "\033[90m"
BOLD = "\033[1m"
RESET = "\033[0m"


class ngl_bomber:
    print(f"{BOLD}{RED}╔{'═' * 82}╗{RESET}")
    print(f"{BOLD}{RED}║{RESET}{' ' * 82}{BOLD}{RED}║{RESET}")
    print(f"{BOLD}{RED}║                   _   _  ____ _         ____   ___  __  __ ____  _____ ____      ║{RESET}")
    print(f"{BOLD}{RED}║                  | \\ | |/ ___| |        | __ ) / _ \\|  \\/  | __ )| ____|  _ \\     ║{RESET}")
    print(f"{BOLD}{RED}║                  |  \\| | |  _| |        |  _ \\| | | | |\\/| |  _ \\|  _| | |_) |    ║{RESET}")
    print(f"{BOLD}{RED}║                  | |\\  | |_| | |___     | |_) | |_| | |  | | |_) | |___|  _ <     ║{RESET}")
    print(f"{BOLD}{RED}║                  |_| \\_|\\____|_____|    |____/ \\___/|_|  |_|____/|_____|_| \\_\\     ║{RESET}")
    print(f"{BOLD}{RED}║{RESET}{' ' * 82}{BOLD}{RED}║{RESET}")
    print(f"{BOLD}{RED}║{' ' * 30}{BOLD}{GREEN}[  B Y   S I O 87  ]{' ' * 32}{BOLD}{RED}║{RESET}")
    print(f"{BOLD}{RED}╚{'═' * 82}╝{RESET}\n")

    def ngl():
        USERNAME = input(f"{BOLD}{RED}[{GREEN}?{RED}]{RESET} {WHITE}ENTER THE USERNAME TO BOMB{RED}:{RESET} {GREEN}")
        MESSAGE = input(f"{BOLD}{RED}[{GREEN}?{RED}]{RESET} {WHITE}ENTER A MESSAGE{RED}:{RESET} {GREEN}").upper()
        TIMES = int(input(f"{BOLD}{RED}[{GREEN}?{RED}]{RESET} {WHITE}ENTER A NUMBER OF TIMES YOU WANT TO SEND{RED}:{RESET} {GREEN}"))
        print(f"{RESET}")

        print(f"{DARK_RED}┌{'─' * 64}┐{RESET}")
        print(f"{DARK_RED}│{RESET} {BOLD}{GREEN}TARGET:{RESET} {WHITE}{USERNAME:<22}{RESET} {BOLD}{RED}COUNT:{RESET} {WHITE}{TIMES:<24}{RESET}{DARK_RED}│{RESET}")
        print(f"{DARK_RED}└{'─' * 64}┘{RESET}\n")

        count = 0
        total = 0
        while True:
            count < TIMES
            count += 1
            url = "https://ngl.link/api/submit"
            headers = {
                "Content-Type": "application/x-www-form-urlencoded",
                "X-Requested-With": "XMLHttpRequest",
                "User-Agent": "Mozilla/5.0",
                "Referer": f"https://ngl.link/{USERNAME}",
            }

            data = {
                "username": USERNAME,
                "question": MESSAGE,
                "deviceId": str(uuid.uuid4()),
                "gameSlug": "",
                "referrer": "",
            }

            try:
                response = requests.post(
                    url,
                    headers=headers,
                    data=data,
                    timeout=15
                )

                is_ok = response.status_code == 200
                status_color = GREEN if is_ok else RED
                status_text = "SUCCESS" if is_ok else "ERROR"
                response_text = f'Delivered "{MESSAGE}"' if is_ok else "Request rejected by server"
                badge = f"{GREEN}✔{RED}" if is_ok else f"{RED}✘{RED}"

                print(f"{BOLD}{RED}[{badge}] MESSAGE SENT TO:{RESET} {BOLD}{GREEN}{USERNAME}{RESET} {GRAY}({count}/{TIMES}){RESET}")
                print(f"{DARK_RED}   ├── {WHITE}Status   {DARK_RED}:{RESET} {BOLD}{status_color}{status_text}{RESET}")
                print(f"{DARK_RED}   └── {WHITE}Response {DARK_RED}:{RESET} {status_color}{response_text}{RESET}")
                print(f"{GRAY}{'─' * 66}{RESET}")
                time.sleep(1)

                if count == TIMES:
                    totals = total + count
                    print(f"\n{BOLD}{GREEN}╔{'═' * 64}╗{RESET}")
                    print(f"{BOLD}{GREEN}║{RESET}  {BOLD}{GREEN}✔ COMPLETED{RESET} {RED}│{RESET} {WHITE}TOTAL MESSAGES SENT:{RESET} {BOLD}{RED}{[totals]}{RESET}{' ' * (28 - len(str([totals])))}{BOLD}{GREEN}║{RESET}")
                    print(f"{BOLD}{GREEN}╚{'═' * 64}╝{RESET}")
                    break

            except requests.RequestException:
                print(f"{BOLD}{RED}[✘] MESSAGE FAILED TO:{RESET} {BOLD}{GREEN}{USERNAME}{RESET} {GRAY}({count}/{TIMES}){RESET}")
                print(f"{DARK_RED}   ├── {WHITE}Status   {DARK_RED}:{RESET} {BOLD}{RED}ERROR{RESET}")
                print(f"{DARK_RED}   └── {WHITE}Response {DARK_RED}:{RESET} {RED}Connection timed out or blocked{RESET}")
                print(f"{GRAY}{'─' * 66}{RESET}")


ngl_bomber.ngl()
