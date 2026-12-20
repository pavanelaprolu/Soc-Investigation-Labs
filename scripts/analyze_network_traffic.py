
import csv
from collections import Counter
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

LOG_FILE = BASE_DIR / "data" / "network-traffic.csv"
OUTPUT_FILE = (
    BASE_DIR / "reports" / "day-06" / "network-analysis-results.txt"
)

# Detection configuration
BLOCKED_THRESHOLD = 3
SENSITIVE_PORTS = {22, 3389, 445}

# Event counters
total_events = 0
allowed_events = 0
blocked_events = 0

blocked_by_ip = Counter()
sensitive_port_events = []
findings = []

# Validate input
if not LOG_FILE.exists():
    raise FileNotFoundError(f"Network dataset not found: {LOG_FILE}")

# Read network records
with LOG_FILE.open("r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    required_columns = {
        "Timestamp", "Source_IP", "Destination_IP",
        "Source_Port", "Destination_Port",
        "Protocol", "Action", "Bytes"
    }

    if not required_columns.issubset(reader.fieldnames or []):
        raise ValueError("Dataset is missing required columns.")

    for row in reader:
        total_events += 1

        source_ip = row["Source_IP"].strip()
        destination_port = int(row["Destination_Port"])
        action = row["Action"].strip().upper()

        if action == "ALLOWED":
            allowed_events += 1

        elif action == "BLOCKED":
            blocked_events += 1
            blocked_by_ip[source_ip] += 1

        if destination_port in SENSITIVE_PORTS:
            sensitive_port_events.append(row)

# Rule 1: Repeated blocked connections
for ip, count in blocked_by_ip.items():
    if count >= BLOCKED_THRESHOLD:
        findings.append(
            f"HIGH: {ip} generated {count} blocked connections."
        )

# Rule 2: Sensitive destination port activity
for event in sensitive_port_events:
    findings.append(
        f"REVIEW: Connection to sensitive port "
        f"{event['Destination_Port']} from "
        f"{event['Source_IP']} to "
        f"{event['Destination_IP']} - "
        f"{event['Action']}."
    )

# Generate report
report = []

report.append("NETWORK TRAFFIC ANALYSIS REPORT")
report.append("=" * 50)

report.append(f"\nTotal network events: {total_events}")
report.append(f"Allowed connections: {allowed_events}")
report.append(f"Blocked connections: {blocked_events}")

report.append("\nBLOCKED CONNECTIONS BY SOURCE IP")
for ip, count in sorted(blocked_by_ip.items()):
    report.append(f"{ip}: {count}")

report.append("\nSENSITIVE PORT ACTIVITY")
report.append(f"Total sensitive port events: {len(sensitive_port_events)}")

report.append("\nDETECTION FINDINGS")
if findings:
    for number, finding in enumerate(findings, start=1):
        report.append(f"{number}. {finding}")
else:
    report.append("No detection rules triggered.")

report.append("\nINVESTIGATION SUMMARY")
report.append(f"Total findings: {len(findings)}")
report.append("Analyst validation is required before incident confirmation.")

# Save output
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE.write_text("\n".join(report), encoding="utf-8")

# Display output
print("\n".join(report))
print(f"\nResults saved to: {OUTPUT_FILE}")
