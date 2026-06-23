# 🛡️ Mini-SOC & Automated Incident Response (SOAR) Architecture

## 📖 Overview
This project is a fully functional, miniature Security Operations Center (SOC) environment. It demonstrates an end-to-end defensive cybersecurity architecture, from detecting network anomalies to automating incident response workflows. 

The lab simulates how enterprise security teams use SIEM (Security Information and Event Management) and SOAR (Security Orchestration, Automation, and Response) to detect, analyze, and mitigate threats in real-time.

## 🏗️ Architecture & Tools Used

1. **Network Intrusion Detection System (NIDS):** `Suricata`
   - Configured with custom signature-based rules to detect malicious traffic and unauthorized access attempts.
2. **SIEM & Data Visualization:** `Elastic Stack (Kibana)`
   - Aggregates and visualizes raw Suricata logs (`eve.json`) into readable, real-time dashboards for Threat Hunting.
3. **SOAR Automation Bot:** `Python`
   - A custom script acting as the nervous system of the SOC. It fetches high-severity alerts and automatically forwards them to the Incident Response platform.
4. **Incident Response Platform (IRP):** `TheHive`
   - The central command dashboard where automated alerts are transformed into formal "Cases" for security analysts. Implements Role-Based Access Control (RBAC).

## 🚀 Key Features
- **Real-time Threat Detection:** Immediate identification of simulated attacks using custom IDS rules.
- **Threat Hunting:** Deep-dive analysis of raw JSON logs to extract Indicators of Compromise (IoCs) such as Source/Destination IPs and Ports.
- **Zero-Touch Alerting:** Automated pipeline that removes the need for manual log checking by pushing critical alerts directly to analysts.
- **Incident Management:** Segregated admin and analyst workflows in TheHive for realistic case management.

## ⚙️ The Pipeline (How It Works)
1. Red Team (Attacker) sends a malicious payload to the target server.
2. **Suricata** detects the signature match and generates an alert log.
3. The log is indexed and visualized in **Kibana**.
4. The **Python SOAR Script** triggers, generating a structured alert in **TheHive**.
5. The Blue Team Analyst reviews the alert in TheHive, extracts the attacker's IP from Kibana, and begins mitigation.

## 📸 Proof of Concept (Screenshots)

![Kibana Dashboard](screenshots/kibana.png)

![TheHive Alert](screenshots/thehive.png)

---
*This project was developed to bridge the gap between theoretical cybersecurity knowledge and hands-on, practical SOC operations.*