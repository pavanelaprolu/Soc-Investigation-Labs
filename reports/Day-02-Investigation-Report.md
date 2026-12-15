# Day 2 – SOC Alert Investigation Report

## 1. Investigation Overview

**Project:** SOC Investigation Labs  
**Day:** 02  
**Investigation Type:** Authentication Alert Analysis  
**Analyst Role:** SOC L1 Analyst  
**Dataset:** sample-alerts.csv  
**Environment:** Simulated SOC Training Environment

## 2. Objective

To investigate suspicious authentication activities, identify potential brute-force attempts, analyze login patterns, and determine whether alerts require escalation.

## 3. Alerts Investigated

### Alert SOC-001

- Username: john
- Source IP: 192.168.1.15
- Destination IP: 192.168.1.100
- Failed Attempts: 8
- Severity: High

**Observation:** Multiple failed login attempts were recorded.

**Assessment:** Suspicious authentication activity requiring further investigation.

**Classification:** Needs Further Investigation.

### Alert SOC-002

- Username: admin
- Source IP: 185.220.101.10
- Destination IP: 192.168.1.100
- Failed Attempts: 15
- Severity: Critical

**Observation:** Repeated failed authentication attempts targeting an administrative account.

**Assessment:** Possible brute-force activity.

**Classification:** Suspicious – Escalation Required.

### Alert SOC-005

- Username: admin
- Source IP: 185.220.101.10
- Destination IP: 192.168.1.100
- Event Type: Successful Login
- Severity: Critical

**Observation:** A successful login occurred from the same source IP associated with repeated failed login attempts.

**Assessment:** Potential account compromise. This requires immediate investigation.

**Classification:** High Priority – Escalation Required.

## 4. Key Findings

1. Multiple failed authentication attempts were observed.
2. An administrative account was targeted.
3. A successful login followed the suspicious failed login activity.
4. The same source IP appeared in both failed and successful login events.
5. The activity requires additional validation using authentication logs and account activity.

## 5. Recommended Actions

- Escalate the incident to SOC L2.
- Verify the administrative login with the account owner.
- Review authentication logs and session activity.
- Check for unusual administrative actions.
- Follow organizational incident response procedures.
- Consider temporarily disabling or restricting the account if compromise is confirmed and policy permits.

## 6. MITRE ATT&CK Mapping

| Technique | Technique ID | Description |
|---|---|---|
| Brute Force | T1110 | Repeated password attempts |
| Valid Accounts | T1078 | Potential misuse of legitimate credentials |

**Note:** These are potential technique mappings based on the simulated scenario, not confirmed attacker behavior.

## 7. Final Conclusion

The investigation identified suspicious authentication activity involving an administrative account.

Repeated failed login attempts followed by a successful login from the same source IP indicate a potential security incident.

The incident should be escalated to SOC L2 for further investigation and validation.

**Investigation Status:** Escalation Recommended.

**Environment:** Simulated Training Dataset.