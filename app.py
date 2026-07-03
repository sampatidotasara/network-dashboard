from flask import Flask, render_template, request, send_file
import os
import bcrypt

from packet_parser import parse_pcap
from analyzer import analyze_packets
from report_generator import generate_csv_report
from database import connection

app = Flask(__name__)

# Secret key for login sessions
app.secret_key = "network_dashboard_secret"

UPLOAD_FOLDER = "uploads"
REPORT_FOLDER = "reports"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["REPORT_FOLDER"] = REPORT_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_file():

    if "pcap_file" not in request.files:
        return "No file selected"

    file = request.files["pcap_file"]

    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    # Parse packets
    packet_data = parse_pcap(filepath)

    # Analyze packets
    statistics = analyze_packets(packet_data)

    # Generate CSV report
    generate_csv_report(statistics)

    return render_template(
        "index.html",
        statistics=statistics,
        packets=packet_data
    )


@app.route("/download-report")
def download_report():

    report_path = os.path.join(
        app.config["REPORT_FOLDER"],
        "network_report.csv"
    )

    if os.path.exists(report_path):
        return send_file(report_path, as_attachment=True)

    return "Report not found."


# --------------------------
# Authentication Pages
# --------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        # We'll save the user here later
        return "Registration Successful!"

    return render_template("register.html")

@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/logout")
def logout():
    return "Logout Successfully"


if __name__ == "__main__":
    app.run(debug=True)
