from scapy.all import rdpcap
from scapy.layers.inet import IP, TCP, UDP, ICMP


def parse_pcap(file_path):
    packets = rdpcap(file_path)

    packet_list = []

    for packet in packets:

        packet_info = {
            "src_ip": None,
            "dst_ip": None,
            "protocol": "Other",
            "src_port": None,
            "dst_port": None,
            "packet_size": len(packet),
            "time": packet.time
        }

        if IP in packet:
            packet_info["src_ip"] = packet[IP].src
            packet_info["dst_ip"] = packet[IP].dst

            if TCP in packet:
                packet_info["protocol"] = "TCP"
                packet_info["src_port"] = packet[TCP].sport
                packet_info["dst_port"] = packet[TCP].dport

            elif UDP in packet:
                packet_info["protocol"] = "UDP"
                packet_info["src_port"] = packet[UDP].sport
                packet_info["dst_port"] = packet[UDP].dport

            elif ICMP in packet:
                packet_info["protocol"] = "ICMP"

        packet_list.append(packet_info)

    return packet_list
