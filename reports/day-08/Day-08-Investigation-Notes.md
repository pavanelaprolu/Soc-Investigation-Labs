# Day 8 - Incident Investigation Notes

## Project
SOC Investigation Labs

## Case ID
SOC-2026-008

## Incident Type
Suspicious Authentication Activity

## Affected Account
employee01

## Source IP
198.51.100.23 (simulated documentation address)

## Evidence Summary

- Total events: 6
- Failed logins: 4
- Successful logins: 1
- Logout events: 1

## Investigation Analysis

Four consecutive failed login attempts were followed by a successful authentication event.

This pattern may indicate password guessing followed by possible account access.

However, the available evidence does not confirm unauthorized access.

## Preliminary Severity
HIGH - Pending validation

## Recommended Actions

- Verify account owner activity.
- Review MFA and authentication records.
- Investigate post-login activity.
- Preserve logs.
- Escalate if compromise is confirmed.

## Investigation Status
Open - Further investigation required.

## Analyst Conclusion

The observed authentication pattern is suspicious and requires further investigation before declaring a confirmed security incident.

Note: This is a simulated investigation exercise.
