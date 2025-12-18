import requests
import sys
import argparse

# Built-in directory wordlist
directories = [
    "/checkout",
    "/cart",
    "/login",
    "/user",
    "/dashboard",
    "/api",
]

# Color definitions
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"

PLUS = f"{RED}[+]{RESET}"

# Argument handling using argparse
parser = argparse.ArgumentParser(
    description="Simple directory enumeration tool for web reconnaissance"
)
parser.add_argument("url", help="Target URL (e.g., http://example.com)")
args = parser.parse_args()

target_url = args.url

# Normalize URL
if target_url.endswith("/"):
    target_url = target_url[:-1]

print(f"{PLUS} Target set to: {target_url}")
print(f"{PLUS} Loaded {len(directories)} directories")

timeout = 5

# Custom User-Agent
headers = {
    "User-Agent": "Dir_Enum_Tool/1.0"
}

print(f"\n{PLUS} Starting directory enumeration...\n")

try:
    for directory in directories:
        url = target_url + directory

        try:
            response = requests.get(url, timeout=timeout, headers=headers)

            if response.status_code == 200:
                print(f"{GREEN}[FOUND] {response.status_code} {url}{RESET}")

            elif response.status_code in [301, 302]:
                print(f"{CYAN}[REDIRECT] {response.status_code} {url}{RESET}")

            elif response.status_code == 403:
                print(f"{YELLOW}[FORBIDDEN] {response.status_code} {url}{RESET}")

        except requests.exceptions.RequestException:
            continue

except KeyboardInterrupt:
    print(f"\n{RED}[!] Scan interrupted by user{RESET}")
    sys.exit(0)

print(f"\n{PLUS} Scan completed.")
