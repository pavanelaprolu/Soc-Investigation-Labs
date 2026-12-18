

**# Day 4 – Linux Authentication Log Investigation Report**



**## 1. Investigation Overview**



**Project: SOC Investigation Labs**

**Day: 04**

**Investigation Type: Linux Authentication Log Analysis**

**Analyst Role: SOC L1 Analyst**

**Dataset: sample-auth.log**

**Tool: Python**



**## 2. Objective**



**To analyze Linux authentication logs and identify repeated SSH login failures, invalid usernames, successful logins, and sudo activity.**



**## 3. Investigation Findings**



**### Finding 1: Repeated Failed SSH Logins**



**Source IP: 203.0.113.50**



**Observed Activity:**

**- Multiple failed SSH login attempts.**

**- Attempts involved invalid usernames and root.**

**- The source generated five failed login events.**



**Assessment:**

**Potential brute-force activity.**



**Classification:**

**Suspicious – Further Investigation Required.**



**### Finding 2: Successful Login After Failed Attempts**



**Source IP: 203.0.113.50**



**Observed Activity:**

**- Multiple failed login events.**

**- A subsequent successful login for admin.**

**- Same source IP was involved.**



**Assessment:**

**Potential unauthorized access. The successful login must be validated.**



**Classification:**

**Escalation Recommended.**



**### Finding 3: Invalid User Activity**



**Source IP: 198.51.100.25**



**Observed Activity:**

**- Invalid username attempts were recorded.**



**Assessment:**

**Possible username enumeration or unauthorized access attempts.**



**Classification:**

**Needs Further Investigation.**



**### Finding 4: Sudo Activity**



**Observed Activity:**

**- Two sudo commands were recorded.**

**- One command accessed the system shadow file.**



**Assessment:**

**Review whether the commands were authorized and performed by legitimate administrators.**



**Classification:**

**Review Required.**



**## 4. Python Automation Results**



**The Python script:**

**- Extracted failed login events.**

**- Counted failed attempts by source IP.**

**- Identified successful login events.**

**- Detected invalid username activity.**

**- Correlated failed and successful login activity.**

**- Extracted sudo events.**



**## 5. Recommended Actions**



**1. Escalate suspicious authentication activity to SOC L2.**

**2. Validate the successful admin login.**

**3. Review additional authentication and system logs.**

**4. Verify sudo commands with authorized administrators.**

**5. Check for unexpected account or privilege changes.**

**6. Apply approved SSH security controls.**



**## 6. Final Conclusion**



**The investigation identified repeated SSH authentication failures, invalid-user activity, successful login activity following failed attempts, and privileged command execution.**



**The identified events require further investigation to determine whether unauthorized access occurred.**



**Investigation Status: Escalation Recommended.**



**Environment: Simulated Linux Authentication Logs.**



