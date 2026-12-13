from pathlib import Path
from scapy.all import IP, TCP, UDP, DNS, DNSQR, DNSRR, Raw, wrpcap

OUTPUT = Path(__file__).resolve().parent / "captures" / "novatel-traffic.pcap"

CLIENT = "192.0.2.10"
DNS_SERVER = "192.0.2.53"
WEB_SERVER = "192.0.2.80"
DOMAIN = "portal.novatel.example"

packets = []

# DNS query
packets.append(
    IP(src=CLIENT, dst=DNS_SERVER)
    / UDP(sport=53000, dport=53)
    / DNS(id=100, rd=1, qd=DNSQR(qname=DOMAIN))
)

# DNS response
packets.append(
    IP(src=DNS_SERVER, dst=CLIENT)
    / UDP(sport=53, dport=53000)
    / DNS(
        id=100,
        qr=1,
        rd=1,
        ra=1,
        qd=DNSQR(qname=DOMAIN),
        an=DNSRR(rrname=DOMAIN, ttl=300, rdata=WEB_SERVER),
        ancount=1
    )
)

# TCP connection
def client_tcp(flags, seq, ack=0):
    return IP(src=CLIENT, dst=WEB_SERVER) / TCP(
        sport=49152, dport=80,
        flags=flags, seq=seq, ack=ack
    )


def server_tcp(flags, seq, ack=0):
    return IP(src=WEB_SERVER, dst=CLIENT) / TCP(
        sport=80, dport=49152,
        flags=flags, seq=seq, ack=ack
    )


# Three-way handshake
packets.append(client_tcp("S", 1000))
packets.append(server_tcp("SA", 5000, 1001))
packets.append(client_tcp("A", 1001, 5001))

# HTTP request
request = (
    f"GET /status HTTP/1.1\r\n"
    f"Host: {DOMAIN}\r\n"
    "User-Agent: NovaTel-Lab\r\n"
    "Connection: close\r\n\r\n"
).encode()

packets.append(
    client_tcp("PA", 1001, 5001) / Raw(load=request)
)

client_seq = 1001 + len(request)

# HTTP response
body = b"NovaTel Lab: Service Operational"

response = (
    "HTTP/1.1 200 OK\r\n"
    "Content-Type: text/plain\r\n"
    f"Content-Length: {len(body)}\r\n"
    "Connection: close\r\n\r\n"
).encode() + body

packets.append(
    server_tcp("PA", 5001, client_seq) / Raw(load=response)
)

server_seq = 5001 + len(response)

packets.append(client_tcp("A", client_seq, server_seq))

# TCP connection termination
packets.append(server_tcp("FA", server_seq, client_seq))
packets.append(client_tcp("A", client_seq, server_seq + 1))
packets.append(client_tcp("FA", client_seq, server_seq + 1))
packets.append(server_tcp("A", server_seq + 1, client_seq + 1))

# Assign synthetic timestamps
for index, packet in enumerate(packets):
    packet.time = 1797000000 + index * 0.1

# Save packets locally
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
wrpcap(str(OUTPUT), packets)

print("=== NovaTel Traffic Generator ===")
print(f"Packets generated: {len(packets)}")
print(f"Output file: {OUTPUT}")
print("Protocols: IPv4, UDP, DNS, TCP, HTTP")
print("Mode: Offline synthetic traffic")
print("No packets transmitted.")