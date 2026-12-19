

**# Day 5 – Python Security Log Investigation Report**



**## 1. Investigation Overview**



**Project: SOC Investigation Labs**

**Day: 05**

**Investigation Type: Automated Security Log Analysis**

**Analyst Role: SOC L1 Analyst**

**Tool: Python**

**Dataset: python-security-events.csv**



**## 2. Objective**



**To automate security event analysis using Python and identify suspicious authentication patterns, privilege escalation, invalid user activity, and unusual process execution.**



**## 3. Investigation Findings**



**### Finding 1: Repeated Failed Login Attempts**



**Source IP: 203.0.113.25**



**Observed Activity:**

**- Five failed login attempts.**

**- Multiple attempts targeted administrative accounts.**



**Assessment:**

**Potential brute-force activity.**



**Classification:**

**High Priority – Investigation Required.**



**### Finding 2: Successful Login After Failed Attempts**



**Source IP: 203.0.113.25**



**Observed Activity:**

**- Repeated failed authentication attempts.**

**- A subsequent successful admin login from the same IP.**



**Assessment:**

**Potential unauthorized access requiring validation.**



**Classification:**

**Critical Priority – Escalation Recommended.**



**### Finding 3: Privilege Escalation**



**Username: admin**

**Source IP: 203.0.113.25**



**Observed Activity:**

**- Elevated privileges detected.**



**Assessment:**

**Review whether privilege assignment was authorized.**



**Classification:**

**Critical – Review Required.**



**### Finding 4: Invalid User Activity**



**Username: test**

**Source IP: 198.51.100.30**



**Observed Activity:**

**- Authentication attempt using an invalid username.**



**Assessment:**

**Possible unauthorized access attempt.**



**Classification:**

**Medium – Investigation Required.**



**### Finding 5: Process Execution**



**Username: admin**

**Source IP: 203.0.113.25**



**Observed Activity:**

**- Unusual process execution event recorded.**



**Assessment:**

**Review process details and associated system activity.**



**Classification:**

**High – Review Required.**



**## 4. Python Automation**



**The Python script successfully:**

**- Loaded CSV security event records.**

**- Counted failed and successful logins.**

**- Identified repeated failed authentication.**

**- Correlated failed and successful login events.**

**- Detected privilege escalation.**

**- Identified invalid user activity.**

**- Flagged process execution for review.**

**- Generated an automated analysis report.**



**## 5. Recommended Actions**



**1. Escalate suspicious authentication activity to SOC L2.**

**2. Validate the successful administrative login.**

**3. Review privilege assignment records.**

**4. Investigate unusual process execution.**

**5. Review additional authentication and endpoint logs.**

**6. Follow organizational incident response procedures.**



**## 6. Final Conclusion**



**Python automation successfully identified multiple suspicious security event patterns in the simulated dataset.**



**The findings demonstrate how Python can support SOC analysts in log analysis, alert detection, and investigation workflows.**



**Investigation Status: Escalation Recommended.**



**Environment: Simulated Training Dataset.**



