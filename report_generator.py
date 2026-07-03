import csv
import os


def generate_csv_report(statistics):

    os.makedirs("reports", exist_ok=True)

    filename = "reports/network_report.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Metric", "Value"])

        writer.writerow(["Total Packets", statistics["total_packets"]])
        writer.writerow(["TCP Packets", statistics["tcp_packets"]])
        writer.writerow(["UDP Packets", statistics["udp_packets"]])
        writer.writerow(["ICMP Packets", statistics["icmp_packets"]])
        writer.writerow(["Other Packets", statistics["other_packets"]])
        writer.writerow(["Average Packet Size", statistics["average_packet_size"]])

    return filename
