

**# Linux Authentication Log Analysis**



**## 1. Introduction**



**Linux authentication logs record login attempts, authentication failures, successful logins, SSH activities, and privilege-related events.**



**SOC analysts monitor these logs to identify unauthorized access and suspicious authentication activities.**



**## 2. Important Linux Log Files**



**| Log File | Purpose |**

**|---|---|**

**| /var/log/auth.log | Authentication events (Ubuntu/Debian) |**

**| /var/log/secure | Authentication events (RHEL-based systems) |**

**| /var/log/syslog | General system events |**

**| /var/log/messages | General system messages (RHEL-based systems) |**



**## 3. Important SSH Authentication Events**



**### Failed Password**

**Indicates an unsuccessful SSH authentication attempt.**



**### Accepted Password**

**Indicates a successful SSH login using password authentication.**



**### Accepted Publickey**

**Indicates a successful SSH login using public-key authentication.**



**### Invalid User**

**Indicates an authentication attempt using a username that does not exist.**



**### Sudo Activity**

**Records commands executed with elevated privileges through sudo.**



**## 4. Common Linux Log Investigation Commands**



**- grep: Search specific patterns in log files.**

**- tail: Display the latest log entries.**

**- cat: Display file contents.**

**- awk: Extract and process log fields.**

**- journalctl: Query systemd journal logs.**



**Examples:**



**grep "Failed password" /var/log/auth.log**



**grep "Accepted" /var/log/auth.log**



**grep "sudo" /var/log/auth.log**



**## 5. Common SSH Security Threats**



**- Brute-force attacks**

**- Password spraying**

**- Unauthorized SSH access**

**- Invalid username attempts**

**- Suspicious privileged activity**



**## 6. SOC Investigation Process**



**1. Collect authentication logs.**

**2. Identify failed login attempts.**

**3. Extract source IP addresses.**

**4. Count repeated authentication failures.**

**5. Identify successful SSH logins.**

**6. Correlate failed and successful login events.**

**7. Review sudo activity.**

**8. Determine suspicious activity.**

**9. Document findings.**

**10. Escalate potential incidents.**



**## 7. Security Recommendations**



**- Use strong passwords.**

**- Enable SSH public-key authentication.**

**- Disable unnecessary remote access.**

**- Apply multi-factor authentication where supported.**

**- Monitor authentication logs regularly.**

**- Restrict SSH access using approved security policies.**



**## 8. Conclusion**



**Linux authentication log analysis helps SOC analysts identify suspicious login patterns, investigate possible brute-force attacks, and detect potential unauthorized access.**



