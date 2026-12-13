# INC-002 — SSH Authentication Failure Analysis

## 1. Incident Summary

| Field | Value |
|---|---|
| Incident ID | INC-002 |
| Date | December 12, 2026 |
| Event time | 02:35:31 (UTC+5) |
| Alert time | 02:35:33.284 (UTC+5) |
| Severity | Low |
| Rule ID | 5710 |
| Rule level | 5 |
| Endpoint | novatel-linux-01 |
| Agent ID | 001 |
| Classification | Authorized security simulation |
| Status | Closed — expected test activity |

## 2. Objective

The objective of this exercise was to configure an additional log source in Wazuh and validate SSH authentication failure detection using synthetic log data.

## 3. Environment

- Wazuh version: 4.12.0
- Operating system: Ubuntu 24.04.5 LTS (WSL2)
- Deployment: Docker Compose
- Log format: syslog
- Detection module: Threat Hunting

## 4. Log Collection Configuration

I created a dedicated synthetic log file:

`/home/akhxkx/labs/novatel-logs/ssh-test.log`

I configured the Wazuh agent to monitor this file using the following configuration:

```xml
<localfile>
  <log_format>syslog</log_format>
  <location>/home/akhxkx/labs/novatel-logs/ssh-test.log</location>
</localfile>
```

The configuration validation returned exit code 0. After restarting the agent, I verified that Wazuh Logcollector was monitoring the file.

## 5. Detection Scenario

I generated a synthetic SSH authentication failure event:

```text
Dec 12 02:35:31 novatel-linux-01 sshd[12345]: Failed password for invalid user testuser from 192.0.2.50 port 54321 ssh2
```

The IP address belongs to a range reserved for documentation and examples.

No actual SSH connections or password guessing attempts were performed.

## 6. Alert Analysis

Wazuh successfully decoded the synthetic log and generated an alert.

| Field | Value |
|---|---|
| Decoder | sshd |
| Rule ID | 5710 |
| Rule level | 5 |
| Description | sshd: Attempt to login using a non-existent user |
| Source IP | 192.0.2.50 |
| Source user | testuser |
| Rule fired times | 1 |

The alert was classified into the following rule groups:

- syslog
- sshd
- authentication_failed
- invalid_login

## 7. Threat Hunting

I used the following query to locate the event in Wazuh Threat Hunting:

```text
agent.name: "novatel-linux-01" AND data.srcip: "192.0.2.50"
```

The dashboard displayed:

| Metric | Count |
|---|---:|
| Total alerts | 1 |
| Authentication failures | 1 |
| Authentication successes | 0 |
| Alerts with level 12 or above | 0 |

## 8. MITRE ATT&CK Mapping

| Technique ID | Technique | Tactic |
|---|---|---|
| T1110.001 | Password Guessing | Credential Access |
| T1021.004 | SSH | Lateral Movement |

These mappings were provided by the Wazuh detection rule. They do not establish that an actual attack or lateral movement occurred.

## 9. Incident Timeline

| Time (UTC+5) | Activity |
|---|---|
| 02:35:09 | Logcollector confirmed monitoring of the test file |
| 02:35:31 | Synthetic authentication failure generated |
| 02:35:33.284 | Wazuh alert recorded |

## 10. Impact Assessment

A failed SSH authentication event may indicate an incorrect username, a configuration error, or suspicious authentication activity.

A single failed authentication event is insufficient to establish a brute-force attack.

In this laboratory, the event was intentionally generated using synthetic data. No actual compromise or operational impact occurred.

## 11. Recommended Response

In a production environment, I would:

1. Review the source IP address and affected account.
2. Correlate the event with other authentication logs.
3. Check for repeated authentication failures.
4. Investigate related successful authentication events.
5. Review SSH access policies.
6. Escalate the incident if additional suspicious activity is confirmed.

No containment action was required for this authorized simulation.

## 12. Evidence

### Synthetic SSH Log

![Synthetic SSH log](../screenshots/10-ssh-synthetic-log.png)

### Threat Hunting Dashboard

![Threat Hunting dashboard](../screenshots/11-ssh-threat-hunting-dashboard.png)

### SSH Alert Details

![SSH alert details](../screenshots/12-ssh-alert-details.png)

## 13. Conclusion

The exercise successfully validated custom log collection, SSH log decoding, rule-based detection, alert investigation, and MITRE ATT&CK mapping using Wazuh.

The synthetic event was identified and investigated without performing any real authentication attacks.

## Disclaimer

NovaTel is a fictional telecommunications company. This project was conducted exclusively for educational purposes in an authorized local laboratory environment.
