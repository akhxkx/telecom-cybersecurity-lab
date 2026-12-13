# SOC / SIEM Lab — Wazuh

## Project Overview

This project demonstrates the deployment and operation of a Security Information and Event Management (SIEM) solution for a fictional telecommunications company called NovaTel.

I deployed Wazuh in a local Docker environment, connected a Linux endpoint, monitored security events, investigated alerts, and performed a security configuration assessment.

## Objectives

- Deploy and configure a SIEM platform.
- Connect and monitor a Linux endpoint.
- Detect unauthorized file modifications in a controlled test.
- Analyze synthetic authentication failure events.
- Investigate security alerts.
- Perform a CIS Benchmark configuration assessment.
- Manually validate automated security findings.
- Prepare technical reports and remediation recommendations.

## Technologies

| Technology | Purpose |
|---|---|
| Wazuh 4.12.0 | Security monitoring and SIEM |
| Docker | Containerized deployment |
| Docker Compose | Service orchestration |
| Ubuntu 24.04 LTS | Monitored Linux endpoint |
| WSL2 | Local Linux environment |
| Bash | System configuration and validation |
| MITRE ATT&CK | Security event classification |
| CIS Benchmark | Configuration assessment |
| SHA-256 | File integrity verification |
| Git | Version control |

## Lab Architecture

```text
Windows Host
|
+-- Docker Desktop
|   |
|   +-- Wazuh Manager
|   +-- Wazuh Indexer
|   +-- Wazuh Dashboard
|
+-- Ubuntu 24.04 LTS (WSL2)
    |
    +-- Wazuh Agent (001)
    +-- File Integrity Monitoring
    +-- Authentication Log Collection
    +-- Security Configuration Assessment
```

All published Wazuh service ports were bound to localhost to limit external exposure.

## Wazuh Deployment

The Wazuh single-node Docker deployment consisted of three components:

- Wazuh Manager — collects and analyzes security events.
- Wazuh Indexer — stores and indexes security data.
- Wazuh Dashboard — provides visualization and investigation capabilities.

A Linux agent named `novatel-linux-01` was registered and successfully connected to the manager.

![Wazuh Dashboard](screenshots/01-wazuh-dashboard.png)

![Active Linux Agent](screenshots/02-wazuh-active-agent.png)

## Security Monitoring Scenarios

### INC-001 — File Integrity Monitoring

I configured Wazuh to monitor a dedicated lab configuration file and performed a controlled modification.

The monitoring system detected the modification and generated an integrity alert.

| Parameter | Result |
|---|---|
| Detection mechanism | File Integrity Monitoring |
| Rule ID | 550 |
| Alert level | 7 |
| Detection mode | Real-time |
| MITRE ATT&CK mapping | T1565.001 |
| Final status | Resolved |

The original file content was restored, and its SHA-256 hash was verified against the original baseline.

![FIM Alert](screenshots/04-fim-detected-alert.png)

![Hash Comparison](screenshots/07-fim-hash-comparison.png)

[Read the full incident report](incident-reports/INC-001-FIM.md)

### INC-002 — SSH Authentication Analysis

I configured Wazuh to collect a dedicated synthetic authentication log and generated a controlled failed-login event.

Wazuh successfully decoded the log entry and generated an alert.

| Parameter | Result |
|---|---|
| Rule ID | 5710 |
| Alert level | 5 |
| Decoder | sshd |
| Test source IP | 192.0.2.50 |
| MITRE ATT&CK mapping | T1110.001, T1021.004 |
| Final status | Closed — expected test activity |

The event was investigated using the Threat Hunting interface.

No real SSH login attempts or password guessing were performed.

![Threat Hunting Dashboard](screenshots/11-ssh-threat-hunting-dashboard.png)

![SSH Alert Details](screenshots/12-ssh-alert-details.png)

[Read the full incident report](incident-reports/INC-002-SSH.md)

### INC-003 — Security Configuration Assessment

I assessed the Linux endpoint using the CIS Ubuntu Linux 24.04 LTS Benchmark v1.0.0.

#### Automated Scan Results

| Metric | Result |
|---|---:|
| Total checks | 279 |
| Passed | 84 |
| Failed | 121 |
| Not applicable | 74 |
| Reported SCA score | 40% |

![SCA Overview](screenshots/13-sca-overview.png)

Five security categories were selected for manual validation.

| Category | Manual Assessment |
|---|---|
| Kernel Module Security | Configuration gap confirmed |
| SSH Security | Not applicable |
| Password Policy | Configuration gap confirmed |
| File Permissions | Passed |
| System Logging | Explicit configuration gap; persistent storage operational |

Manual validation demonstrated that automated scan results require contextual analysis.

The assessment also identified an inconsistency in the remediation guidance displayed for the cramfs kernel module check.

No system configuration remediation was performed during this assessment.

[Read the full assessment report](incident-reports/INC-003-SCA.md)

## Incident and Assessment Reports

| ID | Report | Status |
|---|---|---|
| INC-001 | [File Integrity Monitoring](incident-reports/INC-001-FIM.md) | Resolved |
| INC-002 | [SSH Authentication Analysis](incident-reports/INC-002-SSH.md) | Closed |
| INC-003 | [Security Configuration Assessment](incident-reports/INC-003-SCA.md) | Completed |

## Project Results

- Successfully deployed a three-component Wazuh environment.
- Registered and monitored one Linux endpoint.
- Detected and investigated a controlled file modification.
- Restored file integrity and verified the original SHA-256 hash.
- Detected and analyzed a synthetic authentication failure.
- Reviewed 279 automated CIS configuration checks at the summary level.
- Manually investigated five selected security categories.
- Prepared three technical reports.
- Collected 23 screenshots as supporting evidence.

## Skills Demonstrated

- SIEM deployment and configuration
- Endpoint security monitoring
- Security event analysis
- Threat hunting
- Alert investigation
- File integrity monitoring
- Linux security auditing
- Manual validation of automated findings
- Risk assessment
- MITRE ATT&CK mapping
- Technical documentation
- Incident response fundamentals

## Repository Structure

```text
03-soc-siem-lab/
├── README.md
├── incident-reports/
│   ├── INC-001-FIM.md
│   ├── INC-002-SSH.md
│   └── INC-003-SCA.md
└── screenshots/
    └── 23 evidence screenshots
```

## Limitations

- The environment used a single-node Wazuh deployment.
- Wazuh 4.12.0 was selected as a fixed lab version.
- The monitored endpoint operated inside WSL2.
- Some CIS recommendations may not be applicable to WSL2.
- Authentication events were synthetic.
- MITRE ATT&CK mappings describe rule classifications and do not establish that a real attack occurred.
- Only five selected SCA categories were manually investigated.
- The project does not represent a production-ready SOC infrastructure.
- Production deployment would require additional credential management, certificate management, access controls, updates, and infrastructure hardening.

## Conclusion

This project provided practical experience with SIEM deployment, security monitoring, alert investigation, configuration assessment, and technical reporting.

It demonstrated the importance of combining automated security tools with manual validation and contextual risk analysis.

## Disclaimer

This project was conducted exclusively in a local educational environment.

NovaTel is a fictional telecommunications company created for cybersecurity training purposes. This project is not affiliated with any real telecommunications organization.

No external production systems were targeted or assessed.