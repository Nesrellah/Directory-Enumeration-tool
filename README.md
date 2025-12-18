# Directory Enumeration Tool

## Description
This project is a simple Python-based **directory enumeration tool** designed for web penetration testing reconnaissance.

The tool scans a target web application for common directories and endpoints and reports interesting HTTP response codes.  
It is inspired by tools like **ffuf** and **gobuster**, but implemented from scratch for educational purpose.

---

## Features
- Built-in wordlist of common web directories
- Sends HTTP GET requests to each path
- Detects and reports:
  - **200** – Found
  - **301 / 302** – Redirect
  - **403** – Forbidden
- Colored terminal output for better readability
- Custom User-Agent header
- Graceful handling of network errors and user interruption

---

## Requirements
- Python 3.x
- `requests` library

Install dependency:
```bash
pip install requests
```
## usage
```
python3 dir_enum.py <target_url> (python dir_enum.py http://localhost)

python dir_enum.py -h (to see help)

```
## sample output

```
[+] Target set to: http://localhost
[+] Loaded 8 directories

[+] Starting directory enumeration...

[FOUND] 200 http://localhost/admin
[FORBIDDEN] 403 http://localhost/api
[REDIRECT] 302 http://localhost/login

[+] Scan completed.

```
## Ethical Disclaimer

This tool is intended for educational purposes only.

Only use it on:

- Applications you own

- Local test environments

Unauthorized scanning of systems you do not own or have permission to test is illegal.

## Author
Developed by Nesrellah Adem as part of a web penetration testing learning project.
