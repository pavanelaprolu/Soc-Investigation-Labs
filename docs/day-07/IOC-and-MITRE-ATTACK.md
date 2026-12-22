# IOC Analysis and MITRE ATT&CK Mapping

## 1. Introduction

Indicators of Compromise (IOCs) are pieces of evidence that may indicate suspicious or malicious activity in a computer system or network.

## 2. Types of IOCs

- IP Addresses
- Domains
- File Hashes
- Suspicious URLs
- Email Addresses

## 3. IOC Investigation Process

1. Collect indicators from security logs.
2. Identify suspicious IP addresses and domains.
3. Review related authentication and network events.
4. Determine severity and confidence.
5. Document findings.
6. Map observed behavior to MITRE ATT&CK.

## 4. MITRE ATT&CK Mapping

| Observed Activity | MITRE Technique | Technique ID |
|---|---|---|
| Repeated password guessing attempts | Brute Force: Password Guessing | T1110.001 |
| Unauthorized use of a legitimate account, if confirmed | Valid Accounts | T1078 |
| Unusual network connection | Requires further investigation | Not assigned |

## 5. IOC Handling

- Preserve original log evidence.
- Validate indicators before classifying them as malicious.
- Correlate events across multiple log sources.
- Escalate high-confidence suspicious activity.
- Avoid blocking indicators without sufficient validation.

## 6. Conclusion

IOC analysis helps SOC analysts identify potential security threats and investigate suspicious activity. MITRE ATT&CK provides a structured framework to classify observed attacker behavior.
