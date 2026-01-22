# Module 1: Baseline Snapshot
# Simulated Windows Registry Data

import json
import os
import hashlib
from datetime import datetime

def create_baseline():
    print("\n--- Creating Baseline Snapshot ---")

    # Simulated sensitive registry keys
    simulated_registry = {
        "HKCU_Run": {
            "OneDrive": "C:\\Program Files\\OneDrive\\OneDrive.exe",
            "SecurityHealth": "C:\\Windows\\System32\\SecurityHealthSystray.exe"
        },
        "HKLM_Run": {
            "WindowsDefender": "C:\\Program Files\\Windows Defender\\MSASCuiL.exe"
        },
        "Policies": {
            "DisableTaskManager": "0",
            "DisableCMD": "0"
        }
    }

    # Hash values for integrity
    hashed_data = {}
    for section, keys in simulated_registry.items():
        hashed_data[section] = {}
        for key, value in keys.items():
            hash_val = hashlib.sha256(value.encode()).hexdigest()
            hashed_data[section][key] = {
                "value": value,
                "hash": hash_val
            }

    baseline = {
        "created_at": str(datetime.now()),
        "registry_data": hashed_data
    }

    os.makedirs("data", exist_ok=True)

    with open("data/baseline.json", "w") as f:
        json.dump(baseline, f, indent=4)

    print("Baseline snapshot created successfully!")
    print("Saved at: data/baseline.json")
