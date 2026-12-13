# INC-001 — Configuration File Modification

## 1. Incident Summary

| Field | Value |
|---|---|
| Incident ID | INC-001 |
| Date | December 12, 2026 |
| Detection time | 02:23:32.923 (UTC+5) |
| Severity | Medium |
| Wazuh Rule ID | 550 |
| Rule Level | 7 |
| Endpoint | novatel-linux-01 |
| Agent ID | 001 |
| Detection source | File Integrity Monitoring |
| Classification | Authorized security simulation |
| Status | Resolved / Closed |

## 2. Objective

The objective of this exercise was to configure Wazuh File Integrity Monitoring (FIM) and verify its ability to detect changes to a configuration file in real time.

The exercise was performed in an isolated educational environment representing a fictional telecommunications company, NovaTel.

## 3. Environment

- Wazuh Manager: 4.12.0
- Wazuh Indexer: 4.12.0
- Wazuh Dashboard: 4.12.0
- Wazuh Agent: 4.12.0
- Operating system: Ubuntu 24.04.5 LTS (WSL2)
- Deployment: Docker Compose
- Monitoring mode: Real-time

## 4. Detection Scenario

I created a simulated application configuration file at:

`/home/akhxkx/labs/novatel-fim/service.conf`

I configured the Wazuh agent to monitor the directory using real-time monitoring and content change reporting.

After the initial integrity scan was completed, I intentionally modified the debug parameter in the test configuration file.

Before:

```ini
debug=false
```

After:

```ini
debug=true
```

No production systems or real application configurations were modified.

## 5. Alert Analysis

Wazuh successfully generated the following alert:

| Field | Value |
|---|---|
| Rule ID | 550 |
| Rule description | Integrity checksum changed |
| Rule level | 7 |
| Decoder | syscheck_integrity_changed |
| Event | modified |
| Monitoring mode | realtime |

The alert contained the exact content modification and changes to the file metadata and cryptographic hashes.

## 6. File Integrity Analysis

| Attribute | Before | After |
|---|---|---|
| File size | 90 bytes | 89 bytes |
| Inode | 66290 | 65826 |
| Debug parameter | false | true |
| Modification time | 02:21:39 | 02:23:32 |

### SHA-256 Before

```text
249992e48f2531313ddd5b9f340efe50bc24666aa8ec31bd17eadd0233cc90aa
```

### SHA-256 After

```text
a1aa2ccdfc8adc7fb8ff49b1dcbc9a3977bd496ef226369ed106bbf2d549f9a2
```

The different SHA-256 hashes confirm that the file content changed.

Wazuh also detected changes in the following attributes:

- File size
- Inode
- Modification time
- MD5 hash
- SHA-1 hash
- SHA-256 hash

## 7. MITRE ATT&CK Mapping

| Field | Value |
|---|---|
| Technique ID | T1565.001 |
| Technique | Stored Data Manipulation |
| Tactic | Impact |

This mapping was provided by the Wazuh detection rule. It describes the type of activity but does not establish malicious intent.

## 8. Incident Timeline

| Time (UTC+5) | Activity |
|---|---|
| 02:21:39 | Test configuration file created |
| 02:22:51 | Real-time FIM monitoring started |
| 02:23:32 | Configuration file modified |
| 02:23:32.923 | Modification alert timestamp |

## 9. Impact Assessment

In a production environment, unauthorized changes to application configuration files could result in:

- Exposure of sensitive debugging information.
- Changes to application behavior.
- Security policy violations.
- Reduced confidentiality or integrity.

In this laboratory, the modification was intentional and authorized. No actual security compromise or operational impact occurred.

## 10. Recommended Response

1. Verify whether the configuration change was authorized.
2. Review the file modification details.
3. Compare the current file with a trusted baseline.
4. Restore the original configuration if required.
5. Verify the restored file integrity.
6. Continue monitoring for further changes.
7. Document the investigation and response.

## 11. Evidence

### Test File Modification

![Test file modification](../screenshots/03-fim-test-file-modification.png)

### Detected FIM Alert

![Detected alert](../screenshots/04-fim-detected-alert.png)

### Alert Details

![Alert details](../screenshots/06-fim-alert-details.png)

### File Hash Comparison

![Hash comparison](../screenshots/07-fim-hash-comparison.png)

## 12. Conclusion

The exercise demonstrated successful real-time file integrity monitoring using Wazuh.

I configured a monitored directory, generated a controlled file modification, identified the resulting alert, analyzed file metadata and cryptographic hashes, and reviewed the associated MITRE ATT&CK classification.

The detection workflow was successfully validated from endpoint monitoring to SIEM alert visualization.

## Disclaimer

This project is intended exclusively for educational purposes. NovaTel is a fictional organization. All activities were performed in an authorized local laboratory environment.
## 13. Remediation and Recovery

On December 12, 2026, at 02:30:43 (UTC+5), I restored the original configuration by changing the debug parameter from true to false.

The restored file was verified using SHA-256.

### Restored SHA-256

249992e48f2531313ddd5b9f340efe50bc24666aa8ec31bd17eadd0233cc90aa

The restored hash matched the original baseline hash exactly.

Wazuh detected the restoration as a second file modification event under Rule ID 550.

### Remediation Results

| Verification | Result |
|---|---|
| Original configuration restored | Passed |
| Original SHA-256 matched | Passed |
| Restoration event detected | Passed |
| Operational impact | None |
| Final incident status | Resolved / Closed |

### Remediation Evidence

![Configuration restoration](../screenshots/08-fim-remediation.png)

![Remediation alert](../screenshots/09-fim-remediation-alert.png)

The authorized simulation was successfully completed.
