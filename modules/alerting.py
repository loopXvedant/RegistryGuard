# Module 4: Alert Viewer

import os

def show_alerts():
    print("\n--- Alert Viewer ---")

    alert_file = "logs/alerts.txt"

    if not os.path.exists(alert_file):
        print("No alerts found. Run malware analysis first.")
        return

    with open(alert_file, "r") as f:
        alerts = f.readlines()

    if not alerts:
        print("No alerts available.")
        return

    print("\n--- ALERT LOG ---\n")
    for line in alerts:
        print(line.strip())

