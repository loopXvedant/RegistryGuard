# RegistryGuard - Main Menu
# Windows Registry Change Monitoring System (Simulation)

from modules.baseline import create_baseline
from modules.change_detector import detect_changes
from modules.malware_patterns import analyze_malware_patterns
from modules.alerting import show_alerts
from modules.report_generator import generate_report

def show_menu():
    print("\n" + "=" * 50)
    print("   RegistryGuard - Registry Monitoring System")
    print("=" * 50)
    print("1. Create Baseline Snapshot")
    print("2. Detect Registry Changes")
    print("3. Malware Behavior Analysis")
    print("4. View Alerts")
    print("5. Generate Security Report")
    print("6. Exit")
    print("=" * 50)

def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            create_baseline()
        elif choice == "2":
            detect_changes()
        elif choice == "3":
            analyze_malware_patterns()
        elif choice == "4":
            show_alerts()
        elif choice == "5":
            generate_report()
        elif choice == "6":
            print("\nExiting RegistryGuard. Stay Secure! 🛡️")
            break
        else:
            print("\nInvalid option. Please choose between 1 and 6.")

if __name__ == "__main__":
    main()

