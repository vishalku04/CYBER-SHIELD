
import hashlib
import json
import re
import secrets
import string
from pathlib import Path
from datetime import datetime
from urllib.parse import urlparse
from getpass import getpass

BANNER = r"""
╔══════════════════════════════════════════════╗
║          VISHAL CYBER SHIELD                 ║
║       ADVANCED PYTHON SECURITY TOOL           ║
║                                              ║
║       MADE WITH BY VISHAL PRAJAPATI           ║
╚══════════════════════════════════════════════╝
"""

REPORTS = Path("reports")
REPORTS.mkdir(exist_ok=True)


def save_report(title, result):
    report = {
        "tool": "VISHAL CYBER SHIELD",
        "developer": "Vishal Prajapati",
        "date": datetime.now().isoformat(),
        "task": title,
        "result": result
    }

    filename = REPORTS / (
        "report_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"
    )

    filename.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )
    print(f"\n[+] Report saved: {filename}")


def password_analyzer():
    password = getpass("Enter password (hidden): ")

    score = 0
    checks = {
        "At least 12 characters": len(password) >= 12,
        "Contains uppercase": bool(re.search(r"[A-Z]", password)),
        "Contains lowercase": bool(re.search(r"[a-z]", password)),
        "Contains numbers": bool(re.search(r"\d", password)),
        "Contains special characters": bool(
            re.search(r"[^a-zA-Z0-9]", password)
        )
    }

    print("\n--- PASSWORD SECURITY REPORT ---")

    for label, passed in checks.items():
        print(f"[{'PASS' if passed else 'FAIL'}] {label}")
        score += int(passed)

    if score == 5:
        strength = "STRONG"
    elif score >= 3:
        strength = "MODERATE"
    else:
        strength = "WEAK"

    print(f"\nSecurity Score: {score}/5")
    print(f"Password Rating: {strength}")

    save_report("Password Analysis", {
        "score": f"{score}/5",
        "rating": strength,
        "checks": checks
    })

    password = None


def file_hash_checker():
    filename = input("Enter file path: ").strip()
    path = Path(filename)

    if not path.is_file():
        print("[-] File not found.")
        return

    sha256 = hashlib.sha256()

    try:
        with path.open("rb") as file:
            for chunk in iter(lambda: file.read(65536), b""):
                sha256.update(chunk)

        digest = sha256.hexdigest()

        print("\n--- FILE HASH REPORT ---")
        print("File:", path.name)
        print("SHA-256:", digest)

        save_report("File Hash Check", {
            "file": path.name,
            "sha256": digest
        })

    except OSError as error:
        print("[-] Error:", error)


def verify_file_integrity():
    filename = input("Enter file path: ").strip()
    expected = input("Enter trusted SHA-256 hash: ").strip().lower()

    path = Path(filename)

    if not path.is_file():
        print("[-] File not found.")
        return

    if not re.fullmatch(r"[a-f0-9]{64}", expected):
        print("[-] Invalid SHA-256 format.")
        return

    digest = hashlib.sha256()

    try:
        with path.open("rb") as file:
            for chunk in iter(lambda: file.read(65536), b""):
                digest.update(chunk)

        actual = digest.hexdigest()
        verified = secrets.compare_digest(actual, expected)

        print("\n[+] Integrity:", "MATCH" if verified else "MISMATCH")

        save_report("File Integrity Verification", {
            "file": path.name,
            "expected_hash": expected,
            "actual_hash": actual,
            "verified": verified
        })

    except OSError as error:
        print("[-] Error:", error)


def url_analyzer():
    url = input("Enter URL: ").strip()

    if not url or len(url) > 2048:
        print("[-] Invalid URL length.")
        return

    if any(ord(char) < 32 or char.isspace() for char in url):
        print("[-] URL contains invalid whitespace/control characters.")
        return

    parsed = urlparse(url)

    checks = {
        "HTTPS connection": parsed.scheme.lower() == "https",
        "Valid hostname": bool(parsed.hostname),
        "No embedded username/password": parsed.username is None
        and parsed.password is None,
        "No unusual hostname encoding": bool(
            parsed.hostname and "xn--" not in parsed.hostname.lower()
        )
    }

    print("\n--- URL SECURITY ANALYSIS ---")

    for label, passed in checks.items():
        print(f"[{'PASS' if passed else 'WARNING'}] {label}")

    result = (
        "Basic checks passed"
        if all(checks.values())
        else "One or more warnings found"
    )

    print("\nResult:", result)
    print("Note: This is a basic offline check, not a malware scan.")

    save_report("URL Analysis", {
        "url": url,
        "checks": checks,
        "result": result
    })


def generate_password():
    try:
        length = int(input("Password length (12-64): "))

        if not 12 <= length <= 64:
            print("[-] Choose a length between 12 and 64.")
            return

        alphabet = string.ascii_letters + string.digits + "!@#$%^&*_-+"
        password = "".join(
            secrets.choice(alphabet) for _ in range(length)
        )

        print("\n[+] Generated Password:")
        print(password)
        print("[!] Save it in a trusted password manager.")

    except ValueError:
        print("[-] Enter a valid number.")


def main():
    while True:
        print(BANNER)
        print("""
        [1] Password Strength Analyzer
        [2] SHA-256 File Hash Checker
        [3] File Integrity Verification
        [4] URL Security Analyzer
        [5] Secure Password Generator
        [6] Exit
        """)

        choice = input("VISHAL-SHIELD > ").strip()

        if choice == "1":
            password_analyzer()
        elif choice == "2":
            file_hash_checker()
        elif choice == "3":
            verify_file_integrity()
        elif choice == "4":
            url_analyzer()
        elif choice == "5":
            generate_password()
        elif choice == "6":
            print("\nThank you for using VISHAL CYBER SHIELD!")
            print("Made with by Vishal Prajapati.")
            break
        else:
            print("[-] Invalid option.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
