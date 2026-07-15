from scapy.all import sniff, IP
import csv
from datetime import datetime

csv_file = "packet_logs.csv"

with open(csv_file, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow([
        "Timestamp",
        "Source IP",
        "Destination IP",
        "Protocol",
        "Packet Length"
    ])


def process_packet(packet):

    if packet.haslayer(IP):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = packet[IP].proto
        length = len(packet)

        print("\n==============================")
        print(f"Time      : {timestamp}")
        print(f"Source IP : {src_ip}")
        print(f"Dest IP   : {dst_ip}")
        print(f"Protocol  : {protocol}")
        print(f"Length    : {length} bytes")

        with open(csv_file, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([
                timestamp,
                src_ip,
                dst_ip,
                protocol,
                length
            ])


print("Network Sniffer Started...")
print("Press CTRL + C to stop\n")

sniff(prn=process_packet, store=False)