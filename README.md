# Telecom Cybersecurity Lab

![Cybersecurity](https://img.shields.io/badge/Domain-Cybersecurity-blue)
![Python](https://img.shields.io/badge/Python-3.12-3776AB)
![Linux](https://img.shields.io/badge/Linux-Ubuntu_24.04-E95420)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED)
![Wazuh](https://img.shields.io/badge/SIEM-Wazuh-005571)
![Wireshark](https://img.shields.io/badge/Network-Wireshark-1679A7)
![Status](https://img.shields.io/badge/Status-Completed-success)

## Overview

Telecom Cybersecurity Lab is a hands-on cybersecurity portfolio built around NovaTel, a fictional telecommunications organization.

I designed and implemented a controlled laboratory environment to develop practical skills in web application security, security automation, SOC operations, SIEM monitoring, network traffic analysis, and asset security assessment.

The repository contains four interconnected cybersecurity projects supported by source code, technical reports, test results, packet captures, and screenshots.

The main focus is practical implementation, evidence-based analysis, and defensive cybersecurity.

## Project Modules

| Module | Project | Main Technologies | Status |
|---|---|---|---|
| 01 | [Web Application Security Assessment](01-web-security-assessment/README.md) | OWASP Juice Shop, Burp Suite, Docker | Completed |
| 02 | [Sentinel Security Log Analyzer](02-security-log-analyzer/README.md) | Python, Regex, JSON, CSV, unittest | Completed |
| 03 | [SOC & SIEM Home Lab](03-soc-siem-lab/README.md) | Wazuh, Docker, Linux, CIS Benchmark | Completed |
| 04 | [Network & Asset Security Assessment](04-network-security/README.md) | Wireshark, Scapy, tcpdump, OpenSSL | Completed |

## Key Results

| Metric | Result |
|---|---:|
| Completed cybersecurity projects | 4 |
| Supporting technical screenshots | 59 |
| Passed Python unit tests | 10/10 |
| Documented SOC investigation cases | 3 |
| Security configuration assessment checks | 279 |
| Parsed synthetic SSH authentication events | 18 |
| Documented infrastructure assets | 8 |
| Analyzed network packets | 27 |
| PCAP files | 2 |

All results were obtained within the controlled laboratory environment.

---

## 01 — Web Application Security Assessment

I deployed OWASP Juice Shop using Docker and conducted a structured web application security assessment using Burp Suite Community Edition and browser developer tools.

### Activities

- Local web application deployment.
- HTTP request and response analysis.
- Security header inspection.
- REST API analysis.
- CORS policy review.
- Authentication behavior assessment.
- Session management review.
- Authorization behavior assessment.
- Error handling analysis.

### Results

- Documented application security behavior and configuration observations.
- Produced a structured technical assessment report.
- Collected 10 supporting screenshots.
- Distinguished observed behavior from unconfirmed vulnerabilities.

![Burp Suite HTTP History](01-web-security-assessment/evidence/04-burp-http-history.png)

**[Project Documentation](01-web-security-assessment/README.md)** | **[Technical Report](01-web-security-assessment/REPORT.md)**

---

## 02 — Sentinel Security Log Analyzer

Sentinel is a Python command-line tool that processes synthetic SSH authentication logs, summarizes authentication activity, identifies repeated failed login attempts, and exports structured security reports.

### Features

- Regular expression-based SSH log parsing.
- Successful and failed authentication statistics.
- Source IP address analysis.
- Configurable alert thresholds.
- Rule-based detection of repeated authentication failures.
- JSON and CSV report generation.
- Command-line interface using argparse.
- Automated unit testing.
- Input validation and error handling.

### Analysis Results

| Metric | Result |
|---|---:|
| Input log entries | 20 |
| Parsed authentication events | 18 |
| Successful authentications | 5 |
| Failed authentications | 13 |
| Unique source IP addresses | 5 |
| High-severity alerts | 1 |
| Medium-severity alerts | 1 |
| Passed unit tests | 10/10 |

Sentinel uses Python's standard library and does not require external runtime dependencies.

The detection logic is threshold-based and operates on the supplied log file. Alerts represent suspicious patterns rather than confirmed attacks.

![Sentinel Security Log Analysis](02-security-log-analyzer/screenshots/01-sentinel-analysis.png)

**[Project Documentation](02-security-log-analyzer/README.md)** | **[Python Source Code](02-security-log-analyzer/sentinel.py)**

---

## 03 — SOC & SIEM Home Lab

I deployed a single-node Wazuh environment using Docker and connected an Ubuntu WSL2 endpoint to demonstrate centralized security monitoring and investigation workflows.

### Infrastructure

- Wazuh Manager.
- Wazuh Indexer.
- Wazuh Dashboard.
- Wazuh Endpoint Agent.
- Ubuntu Linux endpoint.
- Docker-based deployment.

### Investigation Cases

| Case | Description | Outcome |
|---|---|---|
| [INC-001](03-soc-siem-lab/incident-reports/INC-001-FIM.md) | File Integrity Monitoring | Detected and investigated a controlled configuration file modification |
| [INC-002](03-soc-siem-lab/incident-reports/INC-002-SSH.md) | SSH Authentication Event | Detected and analyzed a synthetic failed authentication event |
| [INC-003](03-soc-siem-lab/incident-reports/INC-003-SCA.md) | Security Configuration Assessment | Reviewed CIS Benchmark results and manually validated selected findings |

### Security Configuration Assessment

| Metric | Result |
|---|---:|
| Total configuration checks | 279 |
| Passed | 84 |
| Failed | 121 |
| Not applicable | 74 |
| Displayed baseline compliance score | 40% |
| Manually reviewed checks | 5 |

The baseline score represents the initial laboratory configuration. It is not a post-remediation compliance result.

### Skills Demonstrated

- SIEM deployment and configuration.
- Endpoint security monitoring.
- File Integrity Monitoring.
- Security event investigation.
- Threat hunting queries.
- MITRE ATT&CK mapping interpretation.
- CIS Benchmark assessment.
- Manual validation of security findings.
- Incident documentation.

![Wazuh Security Dashboard](03-soc-siem-lab/screenshots/01-wazuh-dashboard.png)

**[Project Documentation](03-soc-siem-lab/README.md)** | **[Investigation Reports](03-soc-siem-lab/incident-reports/)**

---

## 04 — Network & Asset Security Assessment

I conducted a local network and asset security assessment using Linux networking utilities, Wireshark, Python, Scapy, OpenSSL, and tcpdump.

### Activities

- Infrastructure asset identification and classification.
- Network interface and routing inspection.
- Local listening service identification.
- Offline synthetic PCAP generation.
- DNS query and response analysis.
- TCP connection analysis.
- HTTP request and response inspection.
- TCP stream reconstruction.
- Local HTTPS server implementation.
- TLS certificate generation and verification.
- TLS handshake and encrypted traffic analysis.
- Preliminary security risk assessment.

### Results

| Metric | Result |
|---|---|
| Documented assets | 8 |
| Synthetic network packets | 12 |
| Captured local HTTPS packets | 15 |
| Total analyzed packets | 27 |
| Negotiated TLS version | TLS 1.3 |
| Cipher suite | TLS_AES_256_GCM_SHA384 |
| Certificate verification | Successful |
| Documented security observations | 4 |
| Supporting screenshots | 23 |

The project demonstrates the difference between readable plaintext HTTP communication and encrypted HTTPS communication.

![Wireshark Network Traffic Analysis](04-network-security/screenshots/08-wireshark-pcap-overview.png)

**[Project Documentation](04-network-security/README.md)** | **[Technical Report](04-network-security/REPORT.md)** | **[Packet Captures](04-network-security/captures/)**

---

## Lab Architecture

The laboratory combines web application assessment, security automation, endpoint monitoring, and network analysis within a local environment.

```text
Telecom Cybersecurity Lab — NovaTel
|
+-- Windows Host
|   |
|   +-- Wireshark
|   +-- Burp Suite Community Edition
|   +-- Visual Studio Code
|
+-- Docker Desktop
|   |
|   +-- OWASP Juice Shop
|   |
|   +-- Wazuh SIEM Stack
|       +-- Wazuh Manager
|       +-- Wazuh Indexer
|       +-- Wazuh Dashboard
|
+-- Ubuntu WSL2
    |
    +-- Wazuh Endpoint Agent
    +-- Sentinel Log Analyzer
    +-- Python and Scapy
    +-- Linux Networking Utilities
    +-- OpenSSL
    +-- tcpdump
    +-- Local HTTPS Server
```

This diagram represents the logical organization of the laboratory. Individual components were operated during their respective project activities and were not necessarily running simultaneously.

## Technology Stack

| Category | Technologies |
|---|---|
| Operating Systems | Windows, Ubuntu 24.04 LTS, WSL2 |
| Programming | Python 3.12 |
| Containerization | Docker, Docker Compose |
| Web Security | OWASP Juice Shop, Burp Suite |
| SIEM and Endpoint Monitoring | Wazuh 4.12.0 |
| Network Analysis | Wireshark, Scapy, tcpdump |
| Network Protocols | TCP/IP, UDP, DNS, HTTP, HTTPS, TLS |
| Cryptography | OpenSSL, TLS 1.3, X25519, AES-GCM |
| Security Frameworks | OWASP, MITRE ATT&CK, CIS Benchmark |
| Software Testing | Python unittest |
| Data Formats | JSON, CSV, PCAP, Markdown |
| Version Control | Git |
| Development Environment | Visual Studio Code |

## Skills Demonstrated

### Cybersecurity

- Web application security assessment.
- Security configuration assessment.
- Security event analysis.
- Defensive security monitoring.
- Preliminary risk classification.
- Evidence-based security reporting.

### SOC and SIEM

- Wazuh deployment and endpoint integration.
- Security alert investigation.
- Threat hunting.
- File Integrity Monitoring.
- Authentication event analysis.
- Incident documentation.

### Network Security

- TCP/IP protocol analysis.
- Network packet inspection.
- Local service identification.
- Asset inventory management.
- HTTP and HTTPS traffic analysis.
- TLS certificate verification.

### Programming and Automation

- Python scripting.
- Regular expression-based log parsing.
- Command-line application development.
- Rule-based security event detection.
- Structured report generation.
- Automated unit testing.

### System Administration

- Linux command-line administration.
- Docker container management.
- Service configuration and inspection.
- File permission management.
- Git version control.
- Technical troubleshooting.

## Repository Structure

```text
telecom-cybersecurity-lab/
|
├── README.md
├── .gitignore
|
├── 01-web-security-assessment/
│   ├── README.md
│   ├── REPORT.md
│   └── evidence/
|
├── 02-security-log-analyzer/
│   ├── README.md
│   ├── sentinel.py
│   ├── requirements.txt
│   ├── data/
│   ├── reports/
│   ├── screenshots/
│   └── tests/
|
├── 03-soc-siem-lab/
│   ├── README.md
│   ├── incident-reports/
│   └── screenshots/
|
└── 04-network-security/
    ├── README.md
    ├── REPORT.md
    ├── generate_pcap.py
    ├── https_server.py
    ├── requirements.txt
    ├── captures/
    ├── inventory/
    └── screenshots/
```

## Getting Started

Each module contains its own documentation describing the methodology, laboratory requirements, implementation, results, and limitations.

### Run Sentinel

From the repository root:

```bash
cd 02-security-log-analyzer

python3 sentinel.py --file data/auth.log
```

Run the automated tests:

```bash
python3 -m unittest discover -s tests -v
```

Generate JSON and CSV reports:

```bash
python3 sentinel.py --file data/auth.log --export all
```

### Generate Synthetic Network Traffic

From the repository root:

```bash
cd 04-network-security

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

python3 generate_pcap.py
```

Open the generated `captures/novatel-traffic.pcap` file in Wireshark.

The generator creates packets offline without transmitting them over a network.

### Explore the Documentation

For web application security and SIEM activities, refer to the corresponding module documentation.

The repository does not include complete Docker images, deployed Wazuh infrastructure, or private TLS keys.

## Technical Documentation

| Document | Description |
|---|---|
| [Web Application Security Assessment](01-web-security-assessment/REPORT.md) | Detailed web security assessment and observations |
| [Sentinel Documentation](02-security-log-analyzer/README.md) | Application features, usage, detection logic, and testing |
| [INC-001 — File Integrity Monitoring](03-soc-siem-lab/incident-reports/INC-001-FIM.md) | Configuration file modification investigation |
| [INC-002 — SSH Authentication](03-soc-siem-lab/incident-reports/INC-002-SSH.md) | Synthetic authentication event investigation |
| [INC-003 — Security Configuration Assessment](03-soc-siem-lab/incident-reports/INC-003-SCA.md) | CIS Benchmark assessment and manual validation |
| [Network & Asset Security Assessment](04-network-security/REPORT.md) | Network analysis, TLS validation, and risk assessment |
| [Asset Inventory](04-network-security/inventory/assets.csv) | Structured laboratory asset inventory |

## Security and Ethical Scope

All activities were performed within my own controlled laboratory environment.

- No unauthorized third-party systems were tested.
- No production telecommunications infrastructure was accessed.
- Synthetic data was used for log analysis and offline packet generation.
- Network traffic capture was restricted to the local laboratory experiment.
- Private TLS keys were excluded from the repository.
- Security observations were distinguished from confirmed vulnerabilities.

The projects are intended to demonstrate practical cybersecurity skills and responsible security assessment methodology.

## Project Status

All four planned modules have been implemented, tested within their respective laboratory scope, and documented.

Potential future improvements include:

- Time-window-based authentication event correlation in Sentinel.
- Additional automated parser tests.
- Expanded SIEM detection scenarios.
- Configuration remediation and subsequent compliance reassessment.
- More detailed asset and service inventory management.
- Automated security reporting workflows.

These improvements are planned extensions rather than implemented features.

## Disclaimer

NovaTel is a fictional telecommunications organization created exclusively for educational purposes.

This portfolio is an independent laboratory project and is not affiliated with Kcell or any other real telecommunications company.

The documented results do not represent commercial cybersecurity engagements, real production incidents, or confirmed vulnerabilities in third-party infrastructure.