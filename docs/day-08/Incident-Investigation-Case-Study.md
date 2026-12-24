# Incident Investigation Case Study

## 1. Organization Background

A simulated organization identified unusual authentication activity involving an employee account.

## 2. Incident Scenario

The employee account employee01 experienced multiple failed login attempts followed by a successful login from the same source IP address.

The SOC analyst was assigned to investigate the activity.

## 3. Investigation Objective

- Identify suspicious authentication patterns.
- Analyze failed and successful login events.
- Build an incident timeline.
- Assess potential account compromise.
- Recommend appropriate security actions.

## 4. Evidence Sources

Dataset: data/day-08/incident-events.csv

Windows Security Event IDs:
- 4625: Failed logon
- 4624: Successful logon
- 4634: Logoff

## 5. Observed Findings

1. Four failed login attempts were recorded.
2. All attempts involved employee01.
3. The same source IP appeared in all events.
4. A successful login followed the failed attempts.
5. A logout event was recorded afterward.

## 6. Incident Timeline

| Time | Activity | Observation |
|---|---|---|
| 09:00 | Failed login | First failure |
| 09:01 | Failed login | Second failure |
| 09:02 | Failed login | Third failure |
| 09:03 | Failed login | Fourth failure |
| 09:05 | Successful login | Requires validation |
| 09:10 | Logout | Session ended |

## 7. MITRE ATT&CK Mapping

T1110.001 - Password Guessing

Repeated failed authentication attempts are consistent with password-guessing behavior.

T1078 - Valid Accounts

Potentially relevant if further investigation confirms unauthorized use of a legitimate account. The successful login alone does not establish account compromise.

## 8. Incident Severity

Preliminary Severity: HIGH

Reason:
- Repeated authentication failures.
- Successful login after repeated failures.
- Potential unauthorized account access.

Severity must be validated using organizational context and additional evidence.

## 9. Recommended SOC Actions

1. Verify the login with the account owner.
2. Review authentication logs from other systems.
3. Check MFA status and authentication details.
4. Review activities performed after successful login.
5. Preserve relevant security logs.
6. Escalate to the incident response team if compromise is suspected.
7. Reset credentials and revoke sessions if unauthorized access is confirmed.

## 10. Conclusion

The investigation identified a suspicious authentication pattern involving repeated failed login attempts followed by a successful login.

Additional evidence is required to confirm whether the account was compromised.

This case study uses simulated security events for educational purposes.
