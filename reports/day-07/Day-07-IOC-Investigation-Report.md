# Day 7 - IOC Investigation Report

## Project
SOC Investigation Labs

## Objective
Identify and document simulated Indicators of Compromise and map observed security behavior to MITRE ATT&CK.

## Investigation Summary

The simulated IOC dataset contains:

- Two IP address indicators.
- One domain indicator.
- One sample file hash.

## Findings

1. Repeated failed authentication attempts were classified as suspicious.
2. An unusual network connection requires additional investigation.
3. A simulated suspicious domain was identified.
4. The sample hash remains unverified.

## MITRE ATT&CK Analysis

T1110.001 - Password Guessing:

Repeated password guessing attempts can be associated with this technique when supported by authentication evidence.

T1078 - Valid Accounts:

This technique should only be assigned when evidence confirms unauthorized use of a legitimate account.

## Recommended SOC Actions

- Correlate authentication and network logs.
- Check whether any suspicious login succeeded.
- Validate IP addresses and domains using approved threat intelligence sources.
- Preserve evidence for further investigation.
- Escalate confirmed incidents according to SOC procedures.

## Final Conclusion

IOC analysis provides useful information for identifying potential security threats. Combining IOC investigation with MITRE ATT&CK helps SOC analysts understand and document suspicious behavior.

Note: All indicators in this exercise are simulated and have not been verified as malicious.
