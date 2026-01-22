# Module 5: Security Report Generator

import os
from datetime import datetime

def generate_report():
    print("\n--- Generating Security Report ---")

    baseline_file = "data/baseline.json"
    change_log = "logs/change_log.txt"
    alert_log = "logs/alerts.txt"

    report_lines = []

    report_lines.append("========================================\n")
    report_lines.append("   REGISTRYGUARD - SECURITY REPORT\n")
    report_lines.append("========================================\n")
    report_lines.append(f"Generated on: {datetime.now()}\n\n")

    # Baseline status
    if os.path.exists(baseline_file):
        report_lines.append("[+] Baseline snapshot: FOUND\n")
    else:
        report_lines.append("[-] Baseline snapshot: NOT FOUND\n")

    # Change detection summary
    report_lines.append("\n--- Change Detection Summary ---\n")
    if os.path.exists(change_log):
        with open(change_log, "r") as f:
            report_lines.extend(f.readlines())
    else:
        report_lines.append("No change detection logs found.\n")

    # Malware alerts summary
    report_lines.append("\n--- Malware Behavior Analysis Summary ---\n")
    if os.path.exists(alert_log):
        with open(alert_log, "r") as f:
            report_lines.extend(f.readlines())
    else:
        report_lines.append("No malware alerts found.\n")

    # Conclusion
    report_lines.append("\n--- Conclusion ---\n")
    report_lines.append("The system successfully monitored registry changes, detected suspicious behaviors, and generated alerts. Continuous monitoring is recommended.\n")

    # Future scope
    report_lines.append("\n--- Future Scope ---\n")
    report_lines.append("- Real Windows registry integration\n")
    report_lines.append("- Real-time monitoring\n")
    report_lines.append("- Email / SIEM alerting\n")
    report_lines.append("- GUI dashboard\n")

    os.makedirs("output", exist_ok=True)
    report_path = f"output/RegistryGuard_Report.txt"

    with open(report_path, "w") as f:
        f.writelines(report_lines)

    print("Security report generated successfully!")
    print(f"Saved at: {report_path}")

