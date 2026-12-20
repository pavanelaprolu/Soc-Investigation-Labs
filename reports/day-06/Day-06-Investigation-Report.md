

**# Day 6 – Network Traffic Investigation Report**



**## 1. Investigation Overview**



**Project: SOC Investigation Labs**

**Day: 06**

**Investigation Type: Network Traffic Analysis**

**Analyst Role: SOC L1 Analyst**

**Tool: Python**

**Dataset: network-traffic.csv**



**## 2. Objective**



**To analyze network connection records and identify repeated blocked connections and activity involving sensitive destination ports.**



**## 3. Investigation Findings**



**### Finding 1: Repeated Blocked Connections**



**Source IP: 203.0.113.60**



**Observed Activity:**

**- Five blocked network connections.**

**- Attempts involved multiple destination ports.**

**- Repeated connection attempts targeted the same destination host.**



**Assessment:**

**Potential network scanning or unauthorized connection attempts.**



**Classification:**

**High Priority – Investigation Required.**



**### Finding 2: SSH Port Activity**



**Destination Port: 22**



**Observed Activity:**

**- Multiple blocked SSH connection attempts.**



**Assessment:**

**Review the source IP and firewall records to identify the reason for repeated connection attempts.**



**Classification:**

**Needs Further Investigation.**



**### Finding 3: Remote Desktop Port Activity**



**Destination Port: 3389**



**Observed Activity:**

**- Blocked connection attempts targeting Remote Desktop.**



**Assessment:**

**Review whether remote access attempts were expected and authorized.**



**Classification:**

**Review Required.**



**### Finding 4: SMB Port Activity**



**Destination Port: 445**



**Observed Activity:**

**- Blocked connection attempts targeting SMB.**



**Assessment:**

**Investigate possible unauthorized file-sharing or service discovery attempts.**



**Classification:**

**Review Required.**



**## 4. Python Automation Results**



**The Python script successfully:**



**- Loaded network traffic records.**

**- Counted allowed and blocked connections.**

**- Grouped blocked connections by source IP.**

**- Identified repeated blocked connection attempts.**

**- Detected activity involving sensitive destination ports.**

**- Generated an automated analysis report.**



**## 5. Recommended Actions**



**1. Review firewall logs for the suspicious source IP.**

**2. Validate the connection attempts with network administrators.**

**3. Check whether SSH, RDP, and SMB access is authorized.**

**4. Review additional network monitoring records.**

**5. Escalate confirmed suspicious activity to SOC L2.**

**6. Follow organizational network security policies.**



**## 6. Final Conclusion**



**The investigation identified repeated blocked network connections and activity involving SSH, RDP, and SMB destination ports.**



**The automated Python analysis helped identify network events requiring further investigation.**



**Investigation Status: Review and Escalation Recommended.**



**Environment: Simulated Network Traffic Dataset.**



