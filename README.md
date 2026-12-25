# SOC Investigation Labs

## About This Project

SOC Investigation Labs is a hands-on cybersecurity
project focused on Security Operations Center
investigations, security log analysis, threat detection,
IOC investigation and incident response.

This project demonstrates simulated SOC Analyst L1
investigation workflows using Python, security datasets
and structured investigation documentation.

## Project Objectives

- Analyze authentication logs.
- Identify suspicious login activities.
- Detect repeated failed login attempts.
- Investigate network traffic.
- Analyze Indicators of Compromise.
- Map activities to MITRE ATT&CK.
- Prepare incident investigation reports.
- Maintain evidence documentation.
- Generate SHA-256 evidence hashes.

## Technologies Used

- Python
- Linux Fundamentals
- Windows Security Events
- CSV
- SIEM Concepts
- Wazuh
- IBM QRadar
- Microsoft Sentinel
- MITRE ATT&CK
- SHA-256
- Git and GitHub

## Project Modules

| Day | Module |
|---|---|
| 01 | Project Setup |
| 02 | Linux Authentication Investigation |
| 03 | Security Investigation Fundamentals |
| 04 | Python Authentication Log Analysis |
| 05 | Security Event Analysis |
| 06 | Network Traffic Analysis |
| 07 | IOC Investigation |
| 08 | Incident Investigation |
| 09 | Evidence Handling |
| 10 | Evidence Integrity Verification |

## Repository Structure

```text
SOC-Investigation-Labs/
|
|-- data/
|   |-- day-07/
|   |-- day-08/
|   |-- day-09/
|   |-- raw/
|
|-- docs/
|   |-- day-07/
|   |-- day-08/
|   |-- day-09/
|   |-- day-10/
|
|-- reports/
|   |-- day-04/
|   |-- day-05/
|   |-- day-06/
|   |-- day-07/
|   |-- day-08/
|   |-- day-09/
|   |-- day-10/
|
|-- scripts/
|   |-- analyze_auth_logs.py
|   |-- analyze_security_logs.py
|   |-- analyze_network_traffic.py
|   |-- evidence_integrity.py
|
|-- README.md
|-- requirements.txt

Key Investigation
Incident ID: SOC-2026-008

Incident: Suspicious Authentication Activity

Findings:
- Four failed login attempts.
- One successful authentication.
- One logout event.
- Further investigation required.

Evidence Integrity

Implemented SHA-256 hashing to generate
integrity baselines for registered evidence files.

Learning Outcomes

- SOC investigation workflows.
- Security event analysis.
- Python-based log analysis.
- Network traffic investigation.
- IOC identification.
- MITRE ATT&CK mapping.
- Incident response documentation.
- Evidence handling and integrity.

Project Status
COMPLETED - 10 Days of SOC Investigation Labs
Disclaimer

This project uses simulated security logs
and controlled scenarios for educational purposes.

No unauthorized systems are targeted.

Author
Pavan Elaprolu

Cybersecurity | SOC Analyst L1 Portfolio