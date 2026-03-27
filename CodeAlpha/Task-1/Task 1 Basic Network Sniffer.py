from scapy.all import sniff, IP, TCP, UDP, Raw

def process_packet(packet):
    print("\n--- Packet Captured ---")

    if packet.haslayer(IP):
        ip_layer = packet[IP]
        print(f"Source IP: {ip_layer.src}")
        print(f"Destination IP: {ip_layer.dst}")
        print(f"Protocol: {ip_layer.proto}")

    if packet.haslayer(TCP):
        tcp_layer = packet[TCP]
        print("Protocol: TCP")
        print(f"Source Port: {tcp_layer.sport}")
        print(f"Destination Port: {tcp_layer.dport}")

    elif packet.haslayer(UDP):
        udp_layer = packet[UDP]
        print("Protocol: UDP")
        print(f"Source Port: {udp_layer.sport}")
        print(f"Destination Port: {udp_layer.dport}")

    if packet.haslayer(Raw):
        print("Payload Data:", packet[Raw].load)

print("Starting packet capture...")
sniff(prn=process_packet, count=20)