from collections import Counter


def analyze_packets(packet_list):

    total_packets = len(packet_list)

    protocol_counter = Counter()
    source_ips = Counter()
    destination_ips = Counter()
    destination_ports = Counter()

    total_size = 0

    for packet in packet_list:

        # Count protocols
        protocol_counter[packet["protocol"]] += 1

        # Count source IPs
        if packet["src_ip"]:
            source_ips[packet["src_ip"]] += 1

        # Count destination IPs
        if packet["dst_ip"]:
            destination_ips[packet["dst_ip"]] += 1

        # Count destination ports
        if packet["dst_port"]:
            destination_ports[packet["dst_port"]] += 1

        # Total packet size
        total_size += packet["packet_size"]

    # Average packet size
    average_packet_size = 0

    if total_packets > 0:
        average_packet_size = total_size / total_packets

    statistics = {

        "total_packets": total_packets,

        "tcp_packets": protocol_counter["TCP"],

        "udp_packets": protocol_counter["UDP"],

        "icmp_packets": protocol_counter["ICMP"],

        "other_packets": protocol_counter["Other"],

        "average_packet_size": round(average_packet_size, 2),

        "top_source_ips": source_ips.most_common(10),

        "top_destination_ips": destination_ips.most_common(10),

        "top_destination_ports": destination_ports.most_common(10)
    }

    return statistics
