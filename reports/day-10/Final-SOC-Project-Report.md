**# Final SOC Investigation Project Report**



**## 1. Project Information**



**Project: SOC Investigation Labs**



**Author: Pavan Elaprolu**



**Domain: Cybersecurity**



**Role Target: SOC Analyst L1**



**Project Duration: 10 Days**



**## 2. Project Objective**



**To develop practical understanding of SOC**

**investigation workflows through simulated**

**security logs, Python-based analysis,**

**IOC investigation and incident response.**



**## 3. Investigation Activities**



**The project covered:**



**1. SOC environment setup.**

**2. Linux authentication analysis.**

**3. Security event investigation.**

**4. Python log analysis.**

**5. Suspicious login detection.**

**6. Network traffic investigation.**

**7. IOC analysis.**

**8. MITRE ATT\&CK mapping.**

**9. Evidence handling.**

**10. Evidence integrity verification.**



**## 4. Major Investigation**



**Incident ID: SOC-2026-008**



**Incident Type: Suspicious Authentication Activity**



**Affected Account: employee01**



**Source IP: 198.51.100.23**



**Preliminary Severity: High**



**Investigation Status: Open - Further Investigation Required.**



**## 5. Investigation Findings**



**- Four failed login attempts were identified.**

**- A successful login followed the failed attempts.**

**- All events involved the same simulated source IP.**

**- A logout event was recorded.**

**- Further validation is required to confirm**

&#x20; **whether the login was authorized.**



**## 6. MITRE ATT\&CK Mapping**



**T1110.001 - Password Guessing**



**T1078 - Valid Accounts**

**(Potentially relevant if unauthorized account**

**usage is established.)**



**## 7. Evidence Integrity Verification**



**SHA-256 hashing was implemented using Python.**



**The evidence register was used to identify**

**unique evidence source files.**



**Hash values were saved in:**



**reports/day-10/evidence-sha256.csv**



**## 8. Recommendations**



**- Enable Multi-Factor Authentication.**

**- Monitor repeated authentication failures.**

**- Review suspicious source IP activity.**

**- Preserve original security logs.**

**- Validate successful login events.**

**- Escalate confirmed incidents.**

**- Maintain proper evidence documentation.**



**## 9. Final Assessment**



**The project successfully demonstrates**

**a simulated SOC investigation workflow.**



**It covers security log analysis, suspicious**

**activity identification, IOC investigation,**

**incident reporting and evidence integrity.**



**The investigated authentication incident**

**remains open pending further validation.**



**## 10. Final Conclusion**



**SOC Investigation Labs provided practical**

**exposure to fundamental SOC Analyst L1 tasks.**



**The project demonstrates the importance of**

**systematic investigation, evidence preservation,**

**security monitoring and incident documentation.**



**Project Status: Completed**



**Classification: Educational SOC Simulation**



**Author: Pavan Elaprolu**

