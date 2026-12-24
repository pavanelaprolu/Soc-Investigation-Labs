# Security Incident Investigation Report

## 1. Incident Information

Incident ID: SOC-2026-008

Incident Type: Suspicious Authentication Activity

Affected Account: employee01

Source IP: 198.51.100.23

Investigation Status: Open - Further Investigation Required

Preliminary Severity: High

## 2. Executive Summary

A simulated organization identified multiple failed login attempts involving an employee account.

The failed authentication attempts were followed by a successful login from the same source IP.

The SOC analyst reviewed authentication logs, identified suspicious activity and documented investigation findings.

The available evidence indicates potentially suspicious authentication behavior. However, account compromise has not been confirmed.

## 3. Incident Timeline

| Timestamp | Event ID | Activity | Result |
|---|---|---|---|
| 09:00 | 4625 | Failed Login | Failed |
| 09:01 | 4625 | Failed Login | Failed |
| 09:02 | 4625 | Failed Login | Failed |
| 09:03 | 4625 | Failed Login | Failed |
| 09:05 | 4624 | Successful Login | Success |
| 09:10 | 4634 | User Logout | Success |

## 4. Evidence Collected

| Evidence ID | Evidence Description |
|---|---|
| EV-001 | Four failed login attempts |
| EV-002 | Successful authentication event |
| EV-003 | User logout event |
| EV-004 | Simulated suspicious IP indicator |

Refer to data/day-09/evidence-register.csv for evidence details.

## 5. Investigation Findings

Finding 1:
Four consecutive failed authentication attempts were recorded for employee01.

Finding 2:
A successful authentication event occurred after the failed login attempts.

Finding 3:
All recorded authentication events involved the same simulated source IP.

Finding 4:
A logout event was recorded after the successful authentication.

Finding 5:
Additional evidence is required to determine whether the successful login was authorized.

## 6. MITRE ATT&CK Mapping

T1110.001 - Password Guessing

Repeated failed login attempts are consistent with password-guessing behavior.

T1078 - Valid Accounts

Potentially relevant if unauthorized use of a legitimate account is established.

## 7. Impact Assessment

Potential impact:

- Unauthorized account access.
- Exposure of sensitive information.
- Unauthorized actions using employee credentials.

Actual impact has not been established.

## 8. Recommended Containment Actions

1. Verify the successful login with the account owner.
2. Review MFA authentication records.
3. Investigate post-login activities.
4. Revoke active sessions if unauthorized access is confirmed.
5. Reset credentials if compromise is confirmed.
6. Escalate the incident to the incident response team.

## 9. Remediation Recommendations

- Enforce Multi-Factor Authentication.
- Implement account lockout policies.
- Monitor repeated failed login attempts.
- Configure alerts for suspicious authentication patterns.
- Review privileged account access.
- Conduct regular security awareness training.

## 10. Final Analyst Assessment

The investigation identified a suspicious authentication pattern involving repeated failed login attempts followed by successful authentication.

The available evidence is insufficient to confirm account compromise.

Further validation and investigation are required.

Incident Status: Open

Report Classification: Simulated SOC Investigation Exercise

Prepared By: SOC Analyst L1

Note: All data used in this investigation is simulated and intended for educational purposes.
