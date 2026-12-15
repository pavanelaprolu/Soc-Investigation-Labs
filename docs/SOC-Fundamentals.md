
# SOC Fundamentals

## 1. What is a SOC?
A Security Operations Center (SOC) is a centralized team responsible for monitoring, detecting, analyzing, and responding to cybersecurity threats.

## 2. SOC L1 Analyst Responsibilities
- Monitor security alerts.
- Analyze suspicious activities.
- Perform initial alert investigation.
- Identify false positives and true positives.
- Escalate critical incidents to L2 analysts.
- Maintain incident documentation.

## 3. What is SIEM?
Security Information and Event Management (SIEM) collects and analyzes logs from multiple systems to identify suspicious activities.

Examples:
- Splunk
- IBM QRadar
- Microsoft Sentinel
- Wazuh

## 4. Alert Severity Levels

| Severity | Description |
|---|---|
| Critical | Immediate security threat |
| High | Serious suspicious activity |
| Medium | Potential security concern |
| Low | Minor security event |
| Informational | Normal system activity |

## 5. True Positive vs False Positive

**True Positive:** An alert correctly identifies a real security threat.

**False Positive:** An alert identifies suspicious activity that is actually legitimate.

## 6. SOC Investigation Workflow

1. Receive security alert.
2. Review alert details.
3. Identify affected user and system.
4. Analyze relevant logs.
5. Determine alert validity.
6. Document findings.
7. Escalate if required.

## 7. MITRE ATT&CK

MITRE ATT&CK is a knowledge base of real-world adversary tactics and techniques.

Examples:
- Initial Access
- Execution
- Persistence
- Privilege Escalation
- Defense Evasion
- Credential Access
- Discovery
- Exfiltration

## Conclusion

SOC analysts continuously monitor security events, investigate alerts, identify threats, and support incident response to protect organizational systems.
