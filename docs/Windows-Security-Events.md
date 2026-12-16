

**# Windows Security Event Log Analysis**



**## 1. Introduction**



**Windows Event Logs record system activities, security events, application errors, and authentication activities.**



**SOC analysts use Windows Security Logs to investigate suspicious activities and identify possible security threats.**



**## 2. Important Windows Event IDs**



**| Event ID | Description |**

**|---|---|**

**| 4624 | Successful logon |**

**| 4625 | Failed logon |**

**| 4634 | Account logged off |**

**| 4648 | Logon using explicit credentials |**

**| 4672 | Special privileges assigned |**

**| 4688 | New process created |**

**| 4720 | User account created |**

**| 4732 | Member added to security-enabled local group |**



**## 3. Important Logon Types**



**| Logon Type | Description |**

**|---|---|**

**| 2 | Interactive logon |**

**| 3 | Network logon |**

**| 4 | Batch logon |**

**| 5 | Service logon |**

**| 7 | Unlock workstation |**

**| 10 | Remote Interactive (RDP) |**



**## 4. What is Event ID 4624?**



**Event ID 4624 indicates that a logon session was successfully created.**



**SOC analysts examine:**

**- Username**

**- Computer name**

**- Source IP address**

**- Logon type**

**- Timestamp**



**## 5. What is Event ID 4625?**



**Event ID 4625 indicates a failed logon attempt.**



**Repeated failed logins may indicate:**

**- Incorrect password attempts**

**- Brute-force activity**

**- Password spraying**

**- Unauthorized access attempts**



**## 6. What is Event ID 4672?**



**Event ID 4672 indicates special privileges assigned to a new logon.**



**SOC analysts should investigate unexpected privileged logons.**



**## 7. SOC Investigation Process**



**1. Collect Windows Security Logs.**

**2. Identify suspicious Event IDs.**

**3. Review timestamps and usernames.**

**4. Analyze source IP addresses.**

**5. Identify repeated failed logins.**

**6. Correlate failed and successful logins.**

**7. Document findings.**

**8. Escalate suspicious incidents.**



**## 8. Conclusion**



**Windows Security Event Logs provide valuable evidence for detecting suspicious authentication activities and investigating potential security incidents.**



