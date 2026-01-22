# Module 2: Change Detection Engine

import json
import os
import hashlib
from datetime import datetime

def detect_changes():
    print("\n--- Registry Change Detection ---")

    if not os.path.exists("data/baseline.json"):
        print("Baseline not found. Please create baseline first.")
        return

    with open("data/baseline.json", "r") as f:
        baseline = json.load(f)

    baseline_data = baseline["registry_data"]

    # Simulated current registry state (with suspicious changes)
    current_registry = {
        "HKCU_Run": {
            "OneDrive": "C:\\Program Files\\OneDrive\\OneDrive.exe",
            "SecurityHealth": "C:\\Windows\\System32\\SecurityHealthSystray.exe",
            "MalwareLoader": "C:\\Temp\\evil.exe"   # NEW malicious key
        },
        "HKLM_Run": {
            "WindowsDefender": "C:\\Program Files\\Windows Defender\\MSASCuiL.exe"
        },
        "Policies": {
            "DisableTaskManager": "1",  # Modified value
            "DisableCMD": "0"
        }
    }

    print("\nComparing baseline with current registry state...\n")

    changes = []

    for section, keys in current_registry.items():
        if section not in baseline_data:
            changes.append(f"[NEW SECTION] {section}")
            continue

        for key, value in keys.items():
            current_hash = hashlib.sha256(value.encode()).hexdigest()

            if key not in baseline_data[section]:
                changes.append(f"[ADDED] {section} -> {key} = {value}")
            else:
                baseline_hash = baseline_data[section][key]["hash"]
                if current_hash != baseline_hash:
                    old_val = baseline_data[section][key]["value"]
                    changes.append(f"[MODIFIED] {section} -> {key}: {old_val} → {value}")

    # Check for deleted keys
    for section, keys in baseline_data.items():
        if section not in current_registry:
            changes.append(f"[DELETED SECTION] {section}")
        else:
            for key in keys:
                if key not in current_registry[section]:
                    changes.append(f"[DELETED] {section} -> {key}")

    # Log results
    os.makedirs("logs", exist_ok=True)
    log_file = f"logs/change_log.txt"

    with open(log_file, "a") as f:
        f.write(f"\n=== Scan at {datetime.now()} ===\n")
        for c in changes:
            f.write(c + "\n")

    if changes:
        print("Changes Detected:\n")
        for c in changes:
            print(c)
    else:
        print("No changes detected.")

    print(f"\nChanges logged to: {log_file}")

