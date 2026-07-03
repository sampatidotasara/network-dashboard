# 📊 Network Traffic Statistics Dashboard

A Flask-based web application that analyzes network traffic from PCAP files and presents useful statistics through an interactive dashboard.

## 🚀 Features

- Upload and analyze `.pcap` and `.pcapng` files
- Display total packets captured
- Count TCP, UDP, ICMP, and Other packets
- Calculate average packet size
- Visualize protocol distribution using Chart.js
- Display top source IP addresses
- Display top destination IP addresses
- Display top destination ports
- View recent packet details
- Download analysis report as a CSV file
- Live packet capture support (Scapy)

---

## 🛠️ Technologies Used

### Backend
- Python
- Flask
- Scapy

### Frontend
- HTML5
- CSS3
- Bootstrap 5
- Chart.js

### Other Tools
- Git
- GitHub

---

## 📂 Project Structure

```
network-traffic-dashboard/
│
├── app.py
├── analyzer.py
├── packet_parser.py
├── report_generator.py
├── live_capture.py
├── requirements.txt
│
├── uploads/
├── reports/
│
├── static/
│   ├── style.css
│   └── app.js
│
├── templates/
│   └── index.html
│
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/sampatidotasara/network-dashboard.git
```

Move into the project directory

```bash
cd network-dashboard
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

## 📊 Dashboard Features

- Network Statistics Cards
- Protocol Distribution Pie Chart
- Top Source IP Addresses
- Top Destination IP Addresses
- Top Destination Ports
- Recent Packet Table
- CSV Report Download
- Live Packet Capture

---

## 📷 Screenshots

You can add screenshots here after completing the project.

Example:

```
screenshots/dashboard.png
screenshots/chart.png
```

---

## 🎯 Future Improvements

- Search and filter packets
- Traffic timeline visualization
- PDF report generation
- Real-time dashboard updates
- DDoS attack detection alerts
- Geo-location of IP addresses
- Database integration for analysis history

---

## 👩‍💻 Author

**Sampati Dotasara**

GitHub: https://github.com/sampatidotasara

---

## 📄 License

This project is developed for educational and learning purposes.
