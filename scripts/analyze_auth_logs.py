
import re
from collections import Counter, defaultdict
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent.parent / "data" / "sample-auth.log"
OUTPUT_FILE = Path(__file__).resolve().parent.parent / "reports" / "day-04" / "analysis-results.txt"

failed_attempts = Counter()
successful_logins = Counter()
invalid_users = Counter()
suspicious_ips = set()
sudo_events = []

if not LOG_FILE.exists():
    print(f"Error: Log file not found: {LOG_FILE}")
    raise SystemExit(1)

with LOG_FILE.open("r", encoding="utf-8") as file:
    for line in file:
        failed = re.search(
            r"Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+)",
            line
        )

        accepted = re.search(
            r"Accepted (?:password|publickey) for (\S+) from (\d+\.\d+\.\d+\.\d+)",
            line
        )

        invalid = re.search(
            r"Invalid user (\S+) from (\d+\.\d+\.\d+\.\d+)",
            line
        )

        if failed:
            username, ip = failed.groups()
            failed_attempts[ip] += 1

        if accepted:
            username, ip = accepted.groups()
            successful_logins[ip] += 1

        if invalid:
            username, ip = invalid.groups()
            invalid_users[ip] += 1

        if "sudo:" in line:
            sudo_events.append(line.strip())

# Identify IPs with 3 or more failed attempts
for ip, count in failed_attempts.items():
    if count >= 3:
        suspicious_ips.add(ip)

# Identify successful login from an IP with repeated failures
correlated_ips = (
    set(failed_attempts) & set(successful_logins)
)

report = []

report.append("LINUX AUTHENTICATION LOG ANALYSIS")
report.append("=" * 45)

report.append("\n1. FAILED LOGIN ATTEMPTS")
for ip, count in failed_attempts.items():
    report.append(f"{ip}: {count} failed attempts")

report.append("\n2. SUCCESSFUL LOGINS")
for ip, count in successful_logins.items():
    report.append(f"{ip}: {count} successful logins")

report.append("\n3. INVALID USER ACTIVITY")
for ip, count in invalid_users.items():
    report.append(f"{ip}: {count} invalid user events")

report.append("\n4. SUSPICIOUS IP ADDRESSES")
if suspicious_ips:
    for ip in sorted(suspicious_ips):
        report.append(
            f"ALERT: {ip} generated {failed_attempts[ip]} failed logins"
        )
else:
    report.append("No IP crossed the failure threshold.")

report.append("\n5. FAILED AND SUCCESSFUL LOGIN CORRELATION")
for ip in sorted(correlated_ips):
    report.append(
        f"REVIEW REQUIRED: {ip} had failed and successful logins"
    )

report.append("\n6. SUDO ACTIVITY")
for event in sudo_events:
    report.append(event)

report.append("\n7. INVESTIGATION SUMMARY")
report.append(f"Unique failed-login IPs: {len(failed_attempts)}")
report.append(f"Unique successful-login IPs: {len(successful_logins)}")
report.append(f"IPs with repeated failures: {len(suspicious_ips)}")
report.append(f"IPs with both failed and successful logins: {len(correlated_ips)}")
report.append(f"Sudo events: {len(sudo_events)}")

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE.write_text("\n".join(report), encoding="utf-8")

print("\n".join(report))
print(f"\nAnalysis saved to: {OUTPUT_FILE}")
