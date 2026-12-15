
# SOC Alert Triage and Investigation

## 1. What is Alert Triage?

Alert triage is the process of reviewing, prioritizing, and investigating security alerts to determine whether they represent genuine threats.

## 2. Alert Investigation Process

1. Identify the alert name and ID.
2. Check the alert timestamp.
3. Identify the affected host.
4. Identify the source and destination IP addresses.
5. Review the username involved.
6. Examine related security logs.
7. Determine the severity.
8. Classify the alert.
9. Document findings.
10. Escalate suspicious incidents.

## 3. Important Investigation Fields

| Field | Description |
|---|---|
| Alert ID | Unique alert identifier |
| Timestamp | When the event occurred |
| Username | Account involved |
| Source IP | Origin of activity |
| Destination IP | Target system |
| Hostname | Affected computer |
| Event ID | Security event identifier |
| Severity | Alert priority |

## 4. Example Alert Investigation

**Alert Name:** Multiple Failed Login Attempts

**Scenario:** A user account generates several failed login attempts.

Investigation:
- Review authentication logs.
- Identify the username.
- Check source IP address.
- Examine the number of failed attempts.
- Check whether a successful login followed.
- Compare activity with normal user behavior.

Possible Findings:
- Legitimate user entering an incorrect password.
- Suspicious repeated authentication attempts.
- Possible brute-force activity.

## 5. True Positive and False Positive Classification

True Positive:
Evidence confirms suspicious or malicious activity.

False Positive:
Investigation confirms that the activity is legitimate or the alert was incorrectly triggered.

Needs Further Investigation:
Available evidence is insufficient to determine whether the activity is malicious.

## 6. Escalation Criteria

Escalate an alert when:
- Multiple accounts are affected.
- Suspicious successful login follows repeated failures.
- Privileged accounts show unusual activity.
- Evidence indicates possible account compromise.
- Critical systems are affected.

## 7. Investigation Documentation

Every investigation should include:
- Alert details
- Investigation steps
- Evidence collected
- Analyst observations
- Final classification
- Recommended actions

## Conclusion

Effective alert triage helps SOC analysts identify genuine threats, reduce false positives, and escalate security incidents appropriately.
