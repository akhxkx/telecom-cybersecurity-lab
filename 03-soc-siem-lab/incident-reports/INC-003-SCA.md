# INC-003 — Security Configuration Assessment

## 1. Executive Summary

I performed a Security Configuration Assessment (SCA) of a Linux endpoint in the NovaTel cybersecurity lab using Wazuh and the CIS Ubuntu Linux 24.04 LTS Benchmark.

The assessment included automated configuration scanning, manual validation, risk evaluation, and remediation recommendations.

Five security categories were selected for detailed analysis.

## 2. Assessment Information

| Parameter | Value |
|---|---|
| Assessment ID | INC-003 |
| Organization | NovaTel (Fictional) |
| Assessment type | Security Configuration Assessment |
| Assessment dates | December 12–13, 2026 |
| Endpoint | novatel-linux-01 |
| Agent ID | 001 |
| Operating system | Ubuntu 24.04.5 LTS |
| Environment | WSL2 |
| Wazuh version | 4.12.0 |
| Benchmark | CIS Ubuntu Linux 24.04 LTS v1.0.0 |
| Status | Assessment completed |

## 3. Assessment Objectives

- Evaluate the endpoint against CIS security recommendations.
- Identify configuration weaknesses.
- Manually validate automated findings.
- Distinguish confirmed weaknesses from non-applicable checks.
- Develop remediation recommendations.
- Document technical evidence.

## 4. Automated Scan Results

The recorded scan completed on December 12, 2026, at 17:17:12.

| Metric | Result |
|---|---:|
| Total checks | 279 |
| Passed | 84 |
| Failed | 121 |
| Not applicable | 74 |
| Reported SCA score | 40% |

![SCA Overview](../screenshots/13-sca-overview.png)

The reported score represents configuration compliance with the selected benchmark. It does not indicate that the endpoint has been compromised.

## 5. Finding SCA-001 — Kernel Module Security

| Parameter | Value |
|---|---|
| Check ID | 35500 |
| CIS Control | 1.1.1.1 |
| Component | cramfs |
| Automated result | Failed |
| Manual validation | Confirmed |
| Estimated risk | Low |

### Analysis

The cramfs kernel module was available on the endpoint. The module loading configuration did not explicitly prevent it from being loaded.

Manual validation confirmed that:

- The module file existed.
- The modprobe configuration permitted module loading.
- The module was not currently loaded.
- The filesystem was not listed in /proc/filesystems.

An additional observation was that the remediation text displayed by Wazuh referred to freevxfs instead of cramfs. This inconsistency demonstrates the importance of reviewing automated remediation recommendations.

### Recommendation

Evaluate whether the module is required and consider restricting its loading after confirming compatibility with the WSL2 environment.

No kernel configuration changes were performed.

### Evidence

![Kernel Module Finding](../screenshots/14-sca-kernel-module-finding.png)

![Kernel Module Validation](../screenshots/15-sca-kernel-module-validation.png)

## 6. Finding SCA-002 — SSH Configuration Security

| Parameter | Value |
|---|---|
| Check ID | 35640 |
| CIS Control | 5.1.1 |
| Component | SSH server configuration |
| Automated result | Failed |
| Manual validation | Not applicable |
| Estimated risk | Not applicable |

### Analysis

Wazuh reported a failed permissions check for /etc/ssh/sshd_config.

Manual validation established that:

- The openssh-server package was not installed.
- The sshd executable was unavailable.
- The SSH service was inactive and its systemd unit was not found.
- The SSH configuration file and checked RSA host key files did not exist.
- No TCP listener on port 22 was observed.

The failed check did not demonstrate insecure file permissions because the relevant configuration file was absent.

### Recommendation

No remediation is required for the current lab configuration. If an SSH server is deployed in the future, its configuration and file permissions should be reviewed.

### Evidence

![SSH Configuration Finding](../screenshots/16-sca-ssh-configuration-finding.png)

![SSH Configuration Validation](../screenshots/17-sca-ssh-configuration-validation.png)

## 7. Finding SCA-003 — Password Policy

| Parameter | Value |
|---|---|
| Check ID | 35671 |
| CIS Control | 5.3.1.3 |
| Component | libpam-pwquality |
| Automated result | Failed |
| Manual validation | Confirmed |
| Estimated risk | Medium |

### Analysis

The endpoint did not have the libpam-pwquality package installed.

Manual validation confirmed that:

- The password quality configuration file was absent.
- pam_pwquality was not configured.
- pam_pwhistory was not configured.
- The existing pam_unix configuration included obscure and yescrypt.

The system retained basic password checks and password hashing. However, additional password quality and history controls were not configured through the examined PAM password stack.

### Recommendation

Evaluate and implement an appropriate password quality policy for a production environment. Test PAM configuration changes before deployment to avoid authentication disruptions.

No authentication configuration changes were performed.

### Evidence

![Password Policy Finding](../screenshots/18-sca-password-policy-finding.png)

![Password Policy Validation](../screenshots/19-sca-password-policy-validation.png)

## 8. Finding SCA-004 — Critical File Permissions

| Parameter | Value |
|---|---|
| Primary Check ID | 35761 |
| Category | File Permissions |
| Automated result | Passed |
| Manual validation | Confirmed |
| Estimated risk | No issue identified in the selected checks |

### Analysis

Manual inspection produced the following results:

| File | Permissions | Owner | Group |
|---|---|---|---|
| /etc/passwd | 644 | root | root |
| /etc/passwd- | 644 | root | root |
| /etc/group | 644 | root | root |
| /etc/shadow | 640 | root | shadow |
| /etc/gshadow | 640 | root | shadow |

Additional validation confirmed that:

- Root was the only account with UID 0.
- No duplicate UIDs were identified.
- The inspected files did not grant write permissions to ordinary users through their standard permission bits.
- Access to password hash files was restricted.

### Recommendation

Maintain the existing permissions and periodically review ownership and access controls.

No remediation was required for the selected checks.

### Evidence

![File Permissions Finding](../screenshots/20-sca-file-permissions-finding.png)

![File Permissions Validation](../screenshots/21-sca-file-permissions-validation.png)

## 9. Finding SCA-005 — System Logging

| Parameter | Value |
|---|---|
| Check ID | 35715 |
| CIS Control | 6.1.2.4 |
| Component | systemd-journald |
| Automated result | Failed |
| Manual validation | Configuration gap confirmed |
| Estimated risk | Low |

### Analysis

Wazuh reported that persistent journal storage was not explicitly configured.

Manual validation confirmed that:

- The systemd-journald service was active.
- No explicit Storage setting was identified in the examined configuration.
- The /var/log/journal directory existed.
- Journal disk usage was 158.8 MB.
- Journal records from five system boots were available.

The observed behavior was consistent with the default automatic journal storage mode.

Although the explicit configuration requirement was not satisfied, persistent journal storage was functioning. No actual loss of journal history was identified during this assessment.

### Recommendation

Define an explicit journal storage and retention policy for production systems. Evaluate centralized log collection and storage requirements.

No logging configuration changes were performed.

### Evidence

![System Logging Finding](../screenshots/22-sca-logging-finding.png)

![System Logging Validation](../screenshots/23-sca-logging-validation.png)

## 10. Findings Summary

| ID | Category | Wazuh Result | Manual Assessment | Risk |
|---|---|---|---|---|
| SCA-001 | Kernel Modules | Failed | Confirmed | Low |
| SCA-002 | SSH Security | Failed | Not applicable | N/A |
| SCA-003 | Password Policy | Failed | Confirmed | Medium |
| SCA-004 | File Permissions | Passed | Confirmed | None identified |
| SCA-005 | System Logging | Failed | Configuration gap | Low |

The risk ratings are qualitative estimates for the current lab environment and are not official CIS severity ratings.

## 11. Remediation Priorities

1. Evaluate additional password quality controls.
2. Review the necessity of unused kernel modules.
3. Define explicit journal storage and retention requirements.
4. Maintain appropriate system file permissions.
5. Review SSH security if an SSH server is deployed.

All recommendations should be evaluated for compatibility before implementation.

## 12. Assessment Limitations

- The endpoint operated inside WSL2 rather than on a dedicated production server.
- Some CIS recommendations may not be appropriate for this environment.
- Only five selected security categories were manually investigated.
- The remaining failed checks were not individually validated.
- No configuration remediation was implemented during this assessment.
- The assessment does not establish full CIS compliance.

## 13. Conclusion

The assessment demonstrated how Wazuh can identify potential security configuration weaknesses using CIS Benchmark policies.

Manual validation helped distinguish confirmed configuration gaps, non-applicable checks, and correctly implemented security controls.

This exercise improved my understanding of Linux security, configuration auditing, risk assessment, and technical security reporting.

## Disclaimer

This assessment was conducted in an isolated educational environment. NovaTel is a fictional organization created for cybersecurity training purposes. No external production systems were assessed.