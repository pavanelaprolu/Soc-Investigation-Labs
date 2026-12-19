

**# Python-Based Security Log Analysis**



**## 1. Introduction**



**Python is widely used in Security Operations Centers to automate log analysis, identify suspicious activities, and support threat detection.**



**This project demonstrates automated security event analysis using Python.**



**## 2. Objectives**



**- Analyze security event records.**

**- Identify repeated failed login attempts.**

**- Detect successful logins following repeated failures.**

**- Identify privilege escalation activities.**

**- Detect suspicious authentication patterns.**

**- Generate automated investigation reports.**



**## 3. Python Libraries Used**



**| Library | Purpose |**

**|---|---|**

**| csv | Read CSV security logs |**

**| collections | Count and group security events |**

**| pathlib | Manage file paths |**

**| datetime | Process timestamps |**



**## 4. Security Events Analyzed**



**- Failed Login**

**- Successful Login**

**- Invalid User**

**- Privilege Escalation**

**- Process Execution**



**## 5. Detection Rules**



**### Rule 1: Repeated Failed Logins**

**Detect source IP addresses generating three or more failed login attempts.**



**### Rule 2: Suspicious Login Correlation**

**Identify source IP addresses associated with repeated failed logins followed by successful authentication.**



**### Rule 3: Privilege Escalation**

**Identify events involving elevated privileges.**



**### Rule 4: Invalid User Activity**

**Identify authentication attempts involving invalid usernames.**



**## 6. Investigation Workflow**



**1. Load security event records.**

**2. Parse event details.**

**3. Group events by source IP.**

**4. Count authentication failures.**

**5. Correlate failed and successful logins.**

**6. Identify privilege escalation events.**

**7. Generate security alerts.**

**8. Save investigation results.**



**## 7. Conclusion**



**Python-based security log analysis helps SOC analysts automate repetitive investigation tasks, identify suspicious patterns, and improve security monitoring efficiency.**



