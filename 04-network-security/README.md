# Network & Asset Security Assessment

## Overview

This project is the fourth module of the Telecom Cybersecurity Lab, a practical cybersecurity portfolio based on the fictional telecommunications organization NovaTel.

I conducted a local network and asset security assessment to identify infrastructure assets, inspect listening services, analyze network protocols, compare plaintext and encrypted communication, and document potential security risks.

The project combines network security, asset management, traffic analysis, and defensive cybersecurity practices.

## Objectives

- Identify and classify infrastructure assets.
- Review network interfaces and routing information.
- Inspect local listening ports and services.
- Generate synthetic network traffic using Python and Scapy.
- Analyze DNS, TCP, HTTP, and TLS protocols.
- Implement a local HTTPS server.
- Validate TLS certificates and encrypted communication.
- Document security observations and recommendations.

## Technologies and Tools

| Tool | Purpose |
|---|---|
| Ubuntu WSL2 | Linux laboratory environment |
| Docker Desktop | Container infrastructure |
| Wireshark | Network packet analysis |
| Python 3.12 | Traffic generation and HTTPS server |
| Scapy 2.8.0 | Synthetic PCAP generation |
| tcpdump | Local network traffic capture |
| OpenSSL | TLS certificate generation |
| curl | HTTPS connection validation |
| Linux networking utilities | Interface and service inspection |
| Git | Version control |

## Project Structure

```
04-network-security/
├── README.md
├── REPORT.md
├── generate_pcap.py
├── https_server.py
├── requirements.txt
├── captures/
│   ├── novatel-traffic.pcap
│   └── novatel-tls.pcap
├── inventory/
│   └── assets.csv
└── screenshots/
    └── 23 supporting screenshots
```

## Assessment Methodology

The assessment was divided into six stages:

1. Asset identification and classification.
2. Network interface and local service assessment.
3. Synthetic DNS, TCP, and HTTP traffic generation.
4. Network protocol analysis using Wireshark.
5. Local HTTPS implementation and TLS traffic analysis.
6. Risk assessment and technical reporting.

## Asset Inventory

I documented eight infrastructure assets and classified them according to their operational status and importance to the laboratory.

| Criticality | Assets |
|---|---:|
| High | 5 |
| Medium | 3 |
| Total | 8 |

The inventory includes Ubuntu WSL2, Docker Desktop, OWASP Juice Shop, Wazuh components, and Wireshark.

[View Asset Inventory](inventory/assets.csv)

![Asset Inventory](screenshots/03-asset-inventory-table.png)

## Local Network Assessment

I inspected network interfaces, routing information, and local listening sockets.

| Observation | Result |
|---|---|
| TCP listening sockets | 6 |
| UDP sockets | 5 |
| Wildcard TCP listeners | None observed |
| SSH port 22 | Not observed |
| Published Docker service ports | None observed during baseline |

Local socket inspection was limited to the WSL2 environment and does not establish external network reachability.

![Local Listening Ports](screenshots/05-local-listening-ports.png)

## Synthetic Network Traffic Analysis

I generated an offline PCAP file using Python and Scapy.

The capture contains synthetic DNS queries, TCP connection establishment, HTTP communication, and TCP connection termination.

| Protocol | Packets |
|---|---:|
| DNS | 2 |
| TCP | 8 |
| HTTP | 2 |
| Total | 12 |

Protocol counts are based on the Wireshark Protocol column.

No synthetic packets were transmitted over a network.

[View PCAP Generation Script](generate_pcap.py)

[Download Synthetic PCAP](captures/novatel-traffic.pcap)

![Synthetic Traffic Overview](screenshots/08-wireshark-pcap-overview.png)

## HTTP Traffic Analysis

Using Wireshark's Follow TCP Stream feature, I reconstructed the HTTP request and response.

The application data was visible in plaintext.

![HTTP TCP Stream](screenshots/14-http-tcp-stream.png)

This experiment demonstrates the potential confidentiality risks of transmitting sensitive information through unencrypted HTTP connections.

Only synthetic, non-sensitive information was used.

## HTTPS and TLS Analysis

I implemented a local Python HTTPS server and generated a self-signed TLS certificate using OpenSSL.

The service was restricted to the local loopback address.

I validated the HTTPS connection using curl with certificate verification enabled and captured the local traffic using tcpdump.

### TLS Connection Results

| Parameter | Result |
|---|---|
| TLS Version | TLS 1.3 |
| Cipher Suite | TLS_AES_256_GCM_SHA384 |
| Key Agreement | X25519 |
| Handshake Signature | RSASSA-PSS |
| Certificate Verification | Successful |
| HTTP Status | 200 OK |
| Captured Packets | 15 |
| Kernel Packet Drops | 0 |

[View HTTPS Server Source Code](https_server.py)

[Download TLS PCAP](captures/novatel-tls.pcap)

![TLS Server Hello](screenshots/21-tls-server-hello.png)

### Encrypted Communication

Wireshark displayed encrypted TLS records instead of readable HTTP application data.

![Encrypted TLS Stream](screenshots/23-tls-encrypted-tcp-stream.png)

## HTTP vs HTTPS

| Characteristic | HTTP | HTTPS |
|---|---|---|
| IP Addresses Visible | Yes | Yes |
| TCP Ports Visible | Yes | Yes |
| HTTP Headers Readable | Yes | No, without decryption |
| Response Body Readable | Yes | No, without decryption |
| Transport Encryption | No | Yes |
| Cryptographic Integrity | No | Yes |
| TLS Certificate Validation | Not applicable | Successful |

The HTTP capture was generated synthetically, while the HTTPS capture represents an actual local connection.

The comparison demonstrates application data visibility rather than network performance.

## Risk Assessment

| ID | Observation | Severity |
|---|---|---|
| NET-001 | Plaintext HTTP communication | Medium |
| NET-002 | Plaintext DNS communication | Low |
| NET-003 | Unconfirmed UDP port 323 service | Informational |
| NET-004 | Self-signed TLS certificate | Informational |

These observations represent preliminary educational risk classifications, not confirmed production vulnerabilities.

## Security Recommendations

- Use HTTPS for sensitive application communication.
- Maintain secure TLS configurations.
- Validate server certificates.
- Protect private keys and sensitive configuration files.
- Maintain accurate asset and service inventories.
- Investigate unidentified listening services.
- Restrict unnecessary network exposure.
- Perform periodic authorized security assessments.

## Reproducing the Synthetic Capture

From the project directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 generate_pcap.py
```

Open `captures/novatel-traffic.pcap` in Wireshark.

The script generates packets offline without transmitting network traffic.

The HTTPS server source is also included for educational reproduction. A separate local certificate and private key are required. These files are intentionally excluded from the repository.

## Key Results

| Metric | Result |
|---|---:|
| Documented assets | 8 |
| PCAP files | 2 |
| Analyzed packets | 27 |
| Security observations | 4 |
| Supporting screenshots | 23 |
| Technical report sections | 19 |

## Skills Demonstrated

- Network security fundamentals.
- Asset inventory and classification.
- Linux network administration.
- Local service identification.
- Wireshark packet analysis.
- Python and Scapy.
- DNS, TCP, HTTP, and TLS analysis.
- OpenSSL certificate management.
- HTTPS configuration and validation.
- Preliminary security risk assessment.
- Technical documentation.

## Limitations

- The assessment was restricted to a controlled local laboratory.
- The HTTP and DNS traffic was synthetic.
- The HTTPS capture represents actual loopback traffic.
- External network reachability was not assessed.
- The exact cause of the final TCP reset was not investigated.
- The process associated with UDP port 323 was not conclusively identified.
- No production vulnerabilities or real security incidents were confirmed.

## Documentation

The complete technical report includes detailed methodology, protocol analysis, risk classifications, recommendations, and supporting evidence.

**[Read the Full Technical Report](REPORT.md)**

## Disclaimer

NovaTel is a fictional organization created exclusively for educational purposes.

This project is not affiliated with any real telecommunications company.

All activities were performed within my own controlled laboratory using synthetic data and local services.