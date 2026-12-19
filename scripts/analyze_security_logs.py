
import csv
from collections import Counter, defaultdict
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

LOG_FILE = BASE_DIR / "data" / "python-security-events.csv"
OUTPUT_FILE = (
    BASE_DIR / "reports" / "day-05" / "python-analysis-results.txt"
)

# Detection configuration
FAILED_LOGIN_THRESHOLD = 3

# Event storage
events = []
failed_logins = Counter()
successful_logins = Counter()
privilege_events = []
invalid_user_events = []
process_events = []

# Check input file
if not LOG_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {LOG_FILE}")

# Read security events
with LOG_FILE.open("r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(
        line for line in file if line.strip()
    )

    required_columns = {
        "Timestamp", "Event_ID", "Event_Type",
        "Username", "Source_IP", "Destination_Host",
        "Severity", "Details"
    }

    if not required_columns.issubset(reader.fieldnames or []):
        raise ValueError("Dataset is missing required columns.")

    for row in reader:
        events.append(row)

        event_type = row["Event_Type"].strip().upper()
        source_ip = row["Source_IP"].strip()

        if event_type == "FAILED_LOGIN":
            failed_logins[source_ip] += 1

        elif event_type == "SUCCESSFUL_LOGIN":
            successful_logins[source_ip] += 1

        elif event_type == "PRIVILEGE_ESCALATION":
            privilege_events.append(row)

        elif event_type == "INVALID_USER":
            invalid_user_events.append(row)

        elif event_type == "PROCESS_EXECUTION":
            process_events.append(row)

# Generate findings
findings = []

# Rule 1: Repeated failed login detection
for ip, count in failed_logins.items():
    if count >= FAILED_LOGIN_THRESHOLD:
        findings.append(
            f"HIGH: {ip} generated {count} failed login attempts."
        )

# Rule 2: Failed and successful login correlation
for ip in failed_logins:
    if ip in successful_logins and failed_logins[ip] >= FAILED_LOGIN_THRESHOLD:
        findings.append(
            f"CRITICAL: {ip} had repeated failed logins followed "
            "by successful authentication. Validate account activity."
        )

# Rule 3: Privilege escalation
for event in privilege_events:
    findings.append(
        f"CRITICAL: Privilege escalation event detected. "
        f"User={event['Username']}, IP={event['Source_IP']}, "
        f"Host={event['Destination_Host']}."
    )

# Rule 4: Invalid user activity
for event in invalid_user_events:
    findings.append(
        f"MEDIUM: Invalid user attempt. "
        f"User={event['Username']}, IP={event['Source_IP']}."
    )

# Rule 5: Process execution review
for event in process_events:
    findings.append(
        f"REVIEW: Process execution event. "
        f"User={event['Username']}, IP={event['Source_IP']}, "
        f"Host={event['Destination_Host']}."
    )

# Build analysis report
report = []

report.append("PYTHON SECURITY LOG ANALYSIS")
report.append("=" * 55)

report.append(f"\nTotal events analyzed: {len(events)}")
report.append(f"Failed login events: {sum(failed_logins.values())}")
report.append(f"Successful login events: {sum(successful_logins.values())}")
report.append(f"Privilege escalation events: {len(privilege_events)}")
report.append(f"Invalid user events: {len(invalid_user_events)}")
report.append(f"Process execution events: {len(process_events)}")

report.append("\nFAILED LOGINS BY SOURCE IP")
for ip, count in sorted(failed_logins.items()):
    report.append(f"{ip}: {count}")

report.append("\nDETECTION FINDINGS")
if findings:
    for number, finding in enumerate(findings, start=1):
        report.append(f"{number}. {finding}")
else:
    report.append("No detection rules triggered.")

report.append("\nINVESTIGATION SUMMARY")
unique_source_ips = len({
    event['Source_IP']
    for event in events
    if event.get('Source_IP')
})

report.append(f"Unique source IPs: {unique_source_ips}")
report.append(f"Total detection findings: {len(findings)}")

report.append("\nNote: Automated findings require analyst validation.")

# Save output
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE.write_text("\n".join(report), encoding="utf-8")

# Display output
print("\n".join(report))
print(f"\nAnalysis saved to: {OUTPUT_FILE}")
