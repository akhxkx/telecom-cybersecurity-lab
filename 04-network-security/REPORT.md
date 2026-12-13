# Network & Asset Security Assessment

**Project:** Telecom Cybersecurity Lab

**Organization:** NovaTel (Fictional)

**Assessment Period:** December 13–14, 2026

**Assessment Type:** Educational Network and Asset Security Assessment

**Environment:** Local WSL2 Home Lab

**Status:** Completed

---

## 1. Executive Summary

I conducted a network and asset security assessment of the NovaTel educational infrastructure to identify local assets, review listening services, analyze network protocols, and evaluate potential security risks.

The assessment combined Linux system inspection, asset inventory management, synthetic network traffic generation, local HTTPS traffic capture, and packet analysis using Wireshark.

### Key Results

| Metric | Result |
|---|---|
| Identified assets | 8 |
| High-criticality assets | 5 |
| Medium-criticality assets | 3 |
| Local TCP listeners during baseline assessment | 6 |
| Local UDP sockets during baseline assessment | 5 |
| Synthetic HTTP capture | 12 packets |
| Local HTTPS capture | 15 packets |
| Total analyzed packets | 27 |
| Negotiated TLS version | TLS 1.3 |
| Documented observations | 4 |
| Supporting screenshots | 23 |

The assessment demonstrated the difference between plaintext HTTP communication and encrypted HTTPS communication.

No confirmed production vulnerabilities or real security incidents were identified. All experiments were conducted within a controlled educational environment.

---

## 2. Assessment Objectives

The objectives of this assessment were to:

- Identify and classify laboratory infrastructure assets.
- Maintain a structured asset inventory.
- Review local network interfaces and routing information.
- Identify listening ports and associated services.
- Generate synthetic network traffic using Python and Scapy.
- Analyze DNS, TCP, HTTP, and TLS protocols.
- Configure a local HTTPS service.
- Validate TLS certificate verification.
- Capture and analyze encrypted network traffic.
- Identify potential security risks.
- Develop practical security recommendations.
- Document technical findings and supporting evidence.

---

## 3. Scope and Limitations

### 3.1 Assessment Scope

The assessment covered the following components:

- Ubuntu WSL2 environment.
- Docker Desktop infrastructure.
- OWASP Juice Shop.
- Wazuh Manager.
- Wazuh Indexer.
- Wazuh Dashboard.
- Wazuh Agent.
- Wireshark.
- Synthetic DNS and HTTP traffic.
- A locally hosted Python HTTPS server.

### 3.2 Assessment Limitations

The assessment was limited to my own laboratory environment.

No external networks, third-party systems, or production infrastructure were scanned or tested.

The HTTP capture was generated offline using Scapy and does not represent real network communication.

The HTTPS capture represents an actual local connection between curl and a Python HTTPS server.

The asset inventory represents the infrastructure state at the time of the baseline assessment. It does not include every temporary component created during subsequent experiments.

Local listening socket inspection does not independently establish external network reachability.

Risk ratings are preliminary educational assessments rather than formal production vulnerability ratings.

---

## 4. Lab Environment

### 4.1 Technologies and Tools

| Component | Version |
|---|---|
| Operating System | Ubuntu 24.04.5 LTS |
| Virtualization Environment | WSL2 |
| Architecture | x86_64 |
| Docker Engine | 29.10.1 |
| Wireshark | 5.0.0 |
| Python | 3.12.3 |
| Scapy | 2.8.0 |
| tcpdump | 4.99.4 |
| libpcap | 1.10.4 |
| OpenSSL | 3.0.13 |
| curl | 8.5.0 |
| Wazuh | 4.12.0 |

Wireshark was installed on the Windows host, while Python, Scapy, OpenSSL, curl, and tcpdump were used within Ubuntu WSL2.

### Evidence

![Wireshark Environment](screenshots/01-wireshark-environment.png)

---

## 5. Asset Inventory

I created a structured asset inventory to document the main components of the laboratory infrastructure.

Each asset was assigned a unique identifier, asset type, version, purpose, operational status, and criticality level.

### 5.1 Identified Assets

| Asset ID | Asset Name | Status | Criticality |
|---|---|---|---|
| AST-001 | Ubuntu WSL2 | Active | High |
| AST-002 | Docker Desktop | Active | High |
| AST-003 | OWASP Juice Shop | Stopped | Medium |
| AST-004 | Wazuh Manager | Stopped | High |
| AST-005 | Wazuh Indexer | Stopped | High |
| AST-006 | Wazuh Dashboard | Stopped | Medium |
| AST-007 | Wazuh Agent | Inactive | High |
| AST-008 | Wireshark | Available | Medium |

### 5.2 Criticality Distribution

| Criticality | Asset Count | Percentage |
|---|---:|---:|
| High | 5 | 62.5% |
| Medium | 3 | 37.5% |
| Total | 8 | 100% |

Criticality was assigned according to each component's importance to the educational infrastructure.

### 5.3 Operational Status

| Status | Asset Count |
|---|---:|
| Active | 2 |
| Stopped | 4 |
| Inactive | 1 |
| Available | 1 |

The Wazuh components and OWASP Juice Shop were intentionally stopped after completing previous laboratory activities.

Their stopped status was not classified as a security vulnerability.

### Inventory File

[Download Asset Inventory CSV](inventory/assets.csv)

### Evidence

![Local Asset Inventory](screenshots/02-local-asset-inventory.png)

![Asset Inventory Table](screenshots/03-asset-inventory-table.png)

---

## 6. Network Architecture

### 6.1 Logical Laboratory Architecture

The laboratory consists of a Windows host, an Ubuntu WSL2 environment, Docker-managed services, and local network analysis tools.

```text
Windows Host
|
+-- Wireshark
|
+-- Docker Desktop
|   |
|   +-- OWASP Juice Shop
|   +-- Wazuh Manager
|   +-- Wazuh Indexer
|   +-- Wazuh Dashboard
|
+-- Ubuntu WSL2
    |
    +-- Wazuh Agent
    +-- Python / Scapy
    +-- OpenSSL
    +-- tcpdump
    +-- curl
    +-- Local HTTPS Server
```

This diagram represents the logical organization of the laboratory rather than its complete physical or virtual network topology.

### 6.2 Network Interface Assessment

I reviewed the available network interfaces and routing information using Linux networking utilities.

| Parameter | Observed Value |
|---|---|
| Primary Interface | eth0 |
| IPv4 Address | 172.18.21.202 |
| Prefix Length | /20 |
| Subnet Mask | 255.255.240.0 |
| Network Address | 172.18.16.0 |
| Default Gateway | 172.18.16.1 |
| Loopback Address | 127.0.0.1 |

The primary IPv4 address belongs to a private address range.

WSL2 network addresses may change after restarting the environment.

### Evidence

![Network Interfaces](screenshots/04-network-interfaces.png)

---

## 7. Local Service Assessment

I inspected local TCP and UDP sockets to identify listening services and understand the laboratory's baseline network exposure.

### 7.1 Baseline Results

| Parameter | Result |
|---|---|
| TCP Listening Sockets | 6 |
| UDP Sockets | 5 |
| Wildcard TCP Listeners | None observed |
| SSH TCP Port 22 | Not observed |
| Published Docker Service Ports | None observed during baseline |

### 7.2 Service Identification

| Port | Protocol | Identified Service |
|---|---|---|
| 53 | TCP/UDP | DNS-related services |
| 323 | UDP | Unconfirmed local service |
| 21090 | TCP | VS Code Server-related Node.js process |
| 35881 | TCP | VS Code Server-related Node.js process |
| 39785 | TCP | VS Code Server-related Node.js process |

The Node.js processes were associated with the VS Code remote development environment.

DNS listeners on the systemd-resolved loopback addresses were identified. The exact process responsible for the DNS socket at 10.255.255.254 was not independently confirmed.

The process responsible for UDP port 323 was also not conclusively identified.

### 7.3 Security Observations

The absence of wildcard TCP listeners during the baseline assessment was a positive observation.

However, local socket inspection alone does not prove that the Windows host or the entire Docker Desktop environment is inaccessible from external networks.

An open port is not automatically a vulnerability. Its security significance depends on the associated service, configuration, accessibility, and business requirements.

### Evidence

![Local Listening Ports](screenshots/05-local-listening-ports.png)

![Service Identification](screenshots/06-service-identification.png)

---

## 8. Synthetic Network Traffic Generation

I used Python and Scapy to generate a synthetic PCAP file containing DNS, TCP, and HTTP traffic.

The packets were created offline without transmitting them over a network.

### 8.1 Synthetic Network Assets

| Role | IP Address |
|---|---|
| Client | 192.0.2.10 |
| DNS Server | 192.0.2.53 |
| Web Server | 192.0.2.80 |

**Domain:** portal.novatel.example

The IP addresses belong to a documentation address range, and the domain uses the reserved `.example` namespace.

### 8.2 Capture Information

| Parameter | Value |
|---|---|
| File | novatel-traffic.pcap |
| Total Packets | 12 |
| File Size | 1004 bytes |
| Capture Format | PCAP 2.4 |
| Link Type | Raw IPv4 |
| Synthetic Duration | 1.1 seconds |

### 8.3 Protocol Distribution

| Wireshark Protocol Column | Packets |
|---|---:|
| DNS | 2 |
| TCP | 8 |
| HTTP | 2 |
| Total | 12 |

At the transport layer, the capture contains 10 TCP packets and 2 UDP packets.

### Project Files

- [PCAP Generation Script](generate_pcap.py)
- [Synthetic Traffic Capture](captures/novatel-traffic.pcap)
- [Python Dependencies](requirements.txt)

### Evidence

![PCAP Generation](screenshots/07-pcap-generation.png)

![Wireshark PCAP Overview](screenshots/08-wireshark-pcap-overview.png)

---

## 9. DNS Analysis

I analyzed the DNS communication between the synthetic client and DNS server.

### 9.1 DNS Query

| Parameter | Value |
|---|---|
| Frame Number | 1 |
| Source IP | 192.0.2.10 |
| Destination IP | 192.0.2.53 |
| Source Port | 53000 |
| Destination Port | 53 |
| Transport Protocol | UDP |
| Transaction ID | 0x0064 |
| Query Name | portal.novatel.example |
| Query Type | A |
| Query Class | IN |

The client requested an IPv4 address associated with the specified domain.

### Evidence

![DNS Query Analysis](screenshots/09-dns-query-analysis.png)

### 9.2 DNS Response

| Parameter | Value |
|---|---|
| Frame Number | 2 |
| Source IP | 192.0.2.53 |
| Destination IP | 192.0.2.10 |
| Transaction ID | 0x0064 |
| Response Code | No Error |
| Answer Count | 1 |
| Resolved IPv4 Address | 192.0.2.80 |
| Configured TTL | 300 seconds |

The matching transaction ID associates the response with the original query.

### Evidence

![DNS Response Analysis](screenshots/10-dns-response-analysis.png)

### 9.3 Security Considerations

Traditional plaintext DNS exposes query names and response information to observers with access to the relevant network traffic.

Encrypted DNS technologies, such as DNS over TLS and DNS over HTTPS, can improve confidentiality when appropriately deployed.

No DNS spoofing, poisoning, or malicious DNS activity was demonstrated in this experiment.

---

## 10. TCP Analysis

### 10.1 TCP Three-Way Handshake

I analyzed the TCP connection establishment between the synthetic client and web server.

| Frame | Direction | TCP Flags |
|---|---|---|
| 3 | Client to Server | SYN |
| 4 | Server to Client | SYN, ACK |
| 5 | Client to Server | ACK |

The three-way handshake establishes the TCP connection and synchronizes sequence numbers between the endpoints.

| Parameter | Value |
|---|---|
| Client Port | 49152 |
| Server Port | 80 |
| Client Initial Sequence Number | 1000 |
| Server Initial Sequence Number | 5000 |

### Evidence

![TCP Handshake Analysis](screenshots/11-tcp-handshake-analysis.png)

### 10.2 TCP Connection Termination

The synthetic HTTP connection was terminated using FIN and ACK messages.

| Frame | Direction | TCP Flags |
|---|---|---|
| 9 | Server to Client | FIN, ACK |
| 10 | Client to Server | ACK |
| 11 | Client to Server | FIN, ACK |
| 12 | Server to Client | ACK |

This demonstrates an orderly TCP connection termination in the synthetic scenario.

### Evidence

![TCP Termination Analysis](screenshots/15-tcp-termination-analysis.png)

---

## 11. HTTP Analysis

### 11.1 HTTP Request

The synthetic client requested the `/status` endpoint.

```http
GET /status HTTP/1.1
Host: portal.novatel.example
User-Agent: NovaTel-Lab
Connection: close
```

| Parameter | Value |
|---|---|
| Frame Number | 6 |
| HTTP Method | GET |
| Request Path | /status |
| HTTP Version | HTTP/1.1 |
| Destination Port | 80 |
| TCP Payload | 98 bytes |

### Evidence

![HTTP Request Analysis](screenshots/12-http-request-analysis.png)

### 11.2 HTTP Response

The synthetic server returned a successful response.

```http
HTTP/1.1 200 OK
Content-Type: text/plain
Content-Length: 32
Connection: close

NovaTel Lab: Service Operational
```

| Parameter | Value |
|---|---|
| Frame Number | 7 |
| Status Code | 200 OK |
| Content Type | text/plain |
| Content Length | 32 bytes |
| TCP Payload | 116 bytes |

### Evidence

![HTTP Response Analysis](screenshots/13-http-response-analysis.png)

### 11.3 TCP Stream Reconstruction

I used Wireshark's Follow TCP Stream feature to reconstruct the application-layer communication.

The HTTP request headers and response body were visible in plaintext.

The reconstructed stream contained 214 bytes of TCP application payload.

### Evidence

![HTTP TCP Stream](screenshots/14-http-tcp-stream.png)

### 11.4 Security Implications

Plaintext HTTP does not provide transport-layer confidentiality or cryptographic integrity protection.

If sensitive information were transmitted through such a connection, an observer with access to the traffic could potentially read it.

This experiment contained only synthetic, non-sensitive data. No real credential exposure or data breach occurred.

---

## 12. TLS Certificate Generation

To demonstrate encrypted communication, I created a self-signed TLS certificate using OpenSSL.

The certificate and private key were generated outside the Git repository.

### 12.1 Certificate Information

| Parameter | Value |
|---|---|
| Organization | NovaTel Lab |
| Common Name | localhost |
| Certificate Type | Self-Signed |
| Public Key Algorithm | RSA |
| RSA Key Size | 2048 bits |
| Certificate Signature Hash | SHA-256 |
| Validity Period | 30 days |
| Valid From | December 13, 2026, 20:54 UTC |
| Valid Until | January 12, 2027, 20:54 UTC |
| SAN DNS | localhost |
| SAN IP | 127.0.0.1 |
| Private Key Permissions | 600 |

### 12.2 Private Key Protection

The private key was stored outside the project repository and restricted to owner-only read and write permissions.

The key was not password-protected because it was intended for a temporary local laboratory service.

Certificate and private key file extensions were added to the repository's `.gitignore`.

The private key is not included in the project deliverables.

### Evidence

![TLS Certificate Generation](screenshots/16-tls-certificate-generation.png)

---

## 13. HTTPS Connection Validation

I implemented a local HTTPS server using Python's standard HTTP server and SSL libraries.

The server was configured to listen on the loopback address and accept TLS 1.2 or newer.

### 13.1 Server Configuration

| Parameter | Value |
|---|---|
| Listening Address | 127.0.0.1 |
| Listening Port | 8443 |
| Endpoint | /status |
| Minimum TLS Version | TLS 1.2 |
| Response Type | text/plain |

[HTTPS Server Source Code](https_server.py)

### 13.2 Certificate Verification

I connected to the server using curl and explicitly provided the laboratory certificate as a trusted certificate.

Certificate verification remained enabled throughout the experiment.

### 13.3 Connection Results

| Parameter | Negotiated Value |
|---|---|
| TLS Version | TLS 1.3 |
| Cipher Suite | TLS_AES_256_GCM_SHA384 |
| Key Agreement | X25519 |
| Handshake Signature | RSASSA-PSS |
| Certificate Verification | Successful |
| SAN IP Verification | Successful |
| HTTP Status | 200 OK |
| Content Length | 32 bytes |

The server returned the expected response:

```text
NovaTel Lab: Service Operational
```

The response body matched the synthetic HTTP experiment, allowing a direct comparison of plaintext and encrypted communication.

### Evidence

![HTTPS Connection Test](screenshots/17-https-connection-test.png)

---

## 14. TLS Packet Capture

I used tcpdump to capture a separate HTTPS connection between curl and the local Python server.

The capture was restricted to loopback traffic associated with the test service.

### 14.1 Capture Results

| Parameter | Result |
|---|---|
| Capture File | novatel-tls.pcap |
| Interface | lo |
| Captured Packets | 15 |
| Packets Received by Filter | 30 |
| Packets Dropped by Kernel | 0 |
| File Size | Approximately 4.1 KiB |
| Capture Format | PCAP 2.4 |
| Link Type | Ethernet |
| Observed Duration | Approximately 15.17 ms |

The difference between the captured packet count and the filter counter is consistent with possible loopback accounting behavior. Its exact cause was not independently investigated.

### 14.2 Capture File

[Local TLS Traffic Capture](captures/novatel-tls.pcap)

### Evidence

![TLS Packet Capture](screenshots/18-tls-packet-capture.png)

![Wireshark TLS Overview](screenshots/19-wireshark-tls-overview.png)

---

## 15. TLS Handshake Analysis

### 15.1 Client Hello

I analyzed the Client Hello message to identify the cryptographic capabilities offered by the client.

| Parameter | Observed Value |
|---|---|
| Frame Number | 4 |
| Handshake Type | Client Hello |
| Handshake Length | 508 bytes |
| Random Length | 32 bytes |
| Session ID Length | 32 bytes |
| Offered Cipher Suites | 31 |
| Supported Versions | TLS 1.3, TLS 1.2 |
| Key Share | X25519 |
| JA3 Fingerprint | Present |
| JA4 Fingerprint | Present |

The Client Hello contains compatibility fields referring to older TLS versions. These fields do not establish the negotiated protocol version.

The supported_versions extension indicates the actual TLS versions offered by the client.

JA3 and JA4 fingerprints can support defensive traffic classification and anomaly analysis. A fingerprint alone does not establish malicious activity.

### Evidence

![TLS Client Hello](screenshots/20-tls-client-hello.png)

### 15.2 Server Hello

The Server Hello identifies the parameters selected by the server.

| Parameter | Observed Value |
|---|---|
| Frame Number | 6 |
| Handshake Type | Server Hello |
| Handshake Length | 118 bytes |
| Selected TLS Version | TLS 1.3 |
| Selected Cipher Suite | TLS_AES_256_GCM_SHA384 |
| Cipher Suite Identifier | 0x1302 |
| Key Share | X25519 |
| Compression Method | Null |

The selected TLS version and cipher suite matched the results reported by curl.

### Evidence

![TLS Server Hello](screenshots/21-tls-server-hello.png)

### 15.3 Encrypted TLS Records

I identified encrypted TLS records using Wireshark.

Seven packets contained records with an outer content type of Application Data.

| Parameter | Observed Value |
|---|---|
| Selected Frame | 10 |
| Frame Length | 171 bytes |
| TCP Payload | 105 bytes |
| TLS Record Length | 100 bytes |
| Outer Content Type | Application Data (23) |
| Encrypted Data | Present |

TLS 1.3 encrypts handshake messages following Server Hello as well as application traffic.

Therefore, the outer Application Data content type does not necessarily indicate that a record contains an HTTP request or response.

### Evidence

![Encrypted TLS Application Data](screenshots/22-tls-encrypted-application-data.png)

### 15.4 Encrypted TCP Stream

I reconstructed the HTTPS TCP stream using Wireshark.

Unlike the plaintext HTTP stream, the HTTP request headers and response body were not readable without TLS session secrets.

Some unencrypted handshake information remained visible, including the client's offered ALPN protocol identifiers.

### Evidence

![Encrypted TLS TCP Stream](screenshots/23-tls-encrypted-tcp-stream.png)

### 15.5 Connection Termination Observation

The final packet in the local HTTPS capture contained a TCP RST flag.

The HTTPS request had already completed successfully with HTTP 200 OK.

The exact cause of the TCP reset was not investigated. A TCP reset alone is not sufficient evidence of malicious activity.

---

## 16. HTTP vs HTTPS Comparison

The synthetic HTTP capture and actual local HTTPS capture were used to compare the visibility of application data.

| Security Characteristic | HTTP | HTTPS |
|---|---|---|
| IP Addresses Visible | Yes | Yes |
| TCP Ports Visible | Yes | Yes |
| Packet Sizes Visible | Yes | Yes |
| HTTP Headers Readable | Yes | No, without decryption |
| Response Body Readable | Yes | No, without decryption |
| TLS Handshake | No | Yes |
| Transport Confidentiality | No | Yes |
| Cryptographic Integrity | No | Yes |
| TLS Server Authentication | No | Yes, when validated |

### 16.1 Main Observation

The plaintext HTTP capture exposed the request and response contents.

The HTTPS capture contained encrypted TLS records instead of readable HTTP application data.

The HTTPS connection successfully negotiated TLS 1.3 using AES-256-GCM and passed certificate verification.

TLS protects application data but does not conceal all network metadata.

### 16.2 Comparison Limitations

The HTTP capture was generated synthetically, while the HTTPS capture was recorded from an actual local connection.

The captures used different endpoint addresses and server implementations.

Consequently, packet counts, packet sizes, and connection durations should not be interpreted as a controlled HTTP versus HTTPS performance benchmark.

---

## 17. Risk Assessment

### 17.1 Risk Classification

| Severity | Description |
|---|---|
| High | Potentially significant impact requiring prioritized remediation |
| Medium | Meaningful potential security impact requiring review |
| Low | Limited or context-dependent security impact |
| Informational | Observation requiring documentation or further validation |

The ratings below represent preliminary educational risk classifications.

### 17.2 Risk Register

| ID | Observation | Severity | Status |
|---|---|---|---|
| NET-001 | Plaintext HTTP communication | Medium | Demonstrated in synthetic traffic |
| NET-002 | Plaintext DNS communication | Low | Demonstrated in synthetic traffic |
| NET-003 | Unconfirmed UDP port 323 service | Informational | Further validation required |
| NET-004 | Self-signed TLS certificate | Informational | Expected laboratory configuration |

### 17.3 NET-001 — Plaintext HTTP Communication

**Severity:** Medium — Conditional

**Observation:** HTTP request headers and response contents were readable in the synthetic TCP stream.

**Potential Impact:** Sensitive information could be exposed if transmitted over plaintext HTTP in a real environment.

**Recommendation:** Use HTTPS with properly configured TLS and certificate validation for sensitive communication.

**Validation:** The separate local HTTPS experiment demonstrated encrypted communication and successful certificate verification.

**Limitation:** No real sensitive information was transmitted, and no production vulnerability was confirmed.

### 17.4 NET-002 — Plaintext DNS Communication

**Severity:** Low — Context-dependent

**Observation:** DNS queries and responses were readable in the synthetic capture.

**Potential Impact:** DNS communication may expose information about requested domains to network observers.

**Recommendation:** Evaluate approved encrypted DNS solutions where appropriate and maintain secure DNS resolver configurations.

**Limitation:** No malicious DNS activity was observed.

### 17.5 NET-003 — Unconfirmed UDP Port 323 Service

**Severity:** Informational

**Observation:** UDP port 323 was present during the local socket assessment, but its associated process was not conclusively identified.

**Potential Impact:** Incomplete service identification reduces visibility into the local network service inventory.

**Recommendation:** Identify the associated process and determine whether the service is required before making configuration changes.

**Status:** Further validation required.

### 17.6 NET-004 — Self-Signed TLS Certificate

**Severity:** Informational

**Observation:** The local HTTPS service used a self-signed certificate.

**Potential Impact:** Clients that have not explicitly established trust in the certificate may reject the connection.

**Recommendation:** Use certificates issued by an appropriate trusted certificate authority in production environments.

**Laboratory Control:** The certificate was explicitly trusted by curl, and certificate verification remained enabled.

**Status:** Expected and acceptable within the educational environment.

### 17.7 Positive Security Controls

| Security Control | Result |
|---|---|
| TLS 1.3 negotiation | Verified |
| AES-256-GCM encryption | Verified |
| Certificate validation | Successful |
| SAN IP address validation | Successful |
| Local HTTPS loopback binding | Configured and locally tested |
| Private key permissions | Restricted to owner |
| Private key stored outside repository | Verified by laboratory file location |
| Wildcard TCP listeners during baseline | None observed |

---

## 18. Security Recommendations

Based on the assessment results, I developed the following recommendations.

| ID | Recommendation | Priority |
|---|---|---|
| REC-001 | Use HTTPS for sensitive application communication | Medium |
| REC-002 | Maintain secure TLS versions and cipher configurations | Medium |
| REC-003 | Use appropriate trusted certificates in production | Medium |
| REC-004 | Maintain an accurate asset and service inventory | Medium |
| REC-005 | Investigate unidentified listening services | Low |
| REC-006 | Evaluate approved encrypted DNS solutions | Low |
| REC-007 | Restrict unnecessary network service exposure | Medium |
| REC-008 | Protect private keys and other sensitive files | Medium |
| REC-009 | Review software updates and security patches | Medium |
| REC-010 | Perform periodic authorized network assessments | Medium |

### 18.1 Asset Management

Maintain an updated inventory containing asset ownership, software versions, operational status, network exposure, and business criticality.

### 18.2 Network Security

Restrict unnecessary services and regularly review listening ports.

Network exposure should be assessed within an explicitly authorized scope.

### 18.3 Transport Security

Use properly configured HTTPS for sensitive application communication.

Maintain certificate validation and protect private keys against unauthorized access.

### 18.4 Vulnerability Management

Distinguish confirmed vulnerabilities from configuration observations and potential risks.

Validate findings before implementing remediation and document the results of subsequent verification.

### 18.5 Continuous Monitoring

Integrate asset inventory information with security monitoring processes where appropriate.

In an operational environment, security monitoring services should remain available according to organizational requirements.

---

## 19. Conclusion

I completed a network and asset security assessment of the NovaTel educational laboratory.

The assessment documented eight infrastructure assets, reviewed local listening services, and analyzed 27 packets across synthetic HTTP and actual local HTTPS captures.

The project demonstrated:

- Asset identification and classification.
- Linux network and service inspection.
- DNS protocol analysis.
- TCP connection establishment and termination.
- HTTP request and response analysis.
- TCP stream reconstruction.
- TLS certificate generation and validation.
- Local HTTPS server implementation.
- TLS handshake analysis.
- Encrypted network traffic analysis.
- Preliminary security risk assessment.
- Technical reporting and evidence management.

The practical HTTPS experiment successfully negotiated TLS 1.3, used AES-256-GCM encryption, and completed certificate verification.

The results demonstrate the importance of encrypted communication, accurate asset inventories, service visibility, and evidence-based security assessments.

This project strengthened my practical understanding of network security, traffic analysis, cryptographic protocols, and defensive cybersecurity workflows.

---

## Disclaimer

NovaTel is a fictional organization created exclusively for educational purposes.

This project is not affiliated with any real telecommunications company.

All experiments were conducted within my own local laboratory using synthetic data and controlled local services.

The findings do not represent confirmed vulnerabilities in real production infrastructure.