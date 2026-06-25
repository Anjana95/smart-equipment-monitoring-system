"""Run the Smart Equipment Monitoring System demo."""

import json
from pathlib import Path

from maintenance import MaintenanceRequest
from notification import EmailNotification, SMSNotification, TeamsNotification
from utils import (
    generate_dashboard_data,
    generate_sample_engineers,
    generate_sample_equipment,
)


def main() -> None:
    """Create demo objects, print terminal output, and export dashboard JSON."""
    equipment_list = generate_sample_equipment()
    engineers = generate_sample_engineers()

    engineers[0].assign_equipment(equipment_list[0])
    engineers[0].assign_equipment(equipment_list[1])
    engineers[1].assign_equipment(equipment_list[2])

    requests = [
        MaintenanceRequest("MR-001", equipment_list[1], engineers[0], "High"),
        MaintenanceRequest("MR-002", equipment_list[2], engineers[1], "Medium"),
    ]

    print("Smart Equipment Monitoring System")
    print("=" * 40)
    print("\nEquipment Overview:")
    for equipment in equipment_list:
        print(f"- {equipment.display_details()}")

    print("\nEngineer Assignments:")
    for engineer in engineers:
        print(f"- {engineer.display_assignments()}")

    print("\nMaintenance Requests:")
    for request in requests:
        print(f"- {request.open_request()}")

    print("\nPolymorphic Maintenance Actions:")
    for engineer in engineers:
        for result in engineer.perform_maintenance_on_assigned_equipment():
            print(f"- {result}")

    print("\nNotifications:")
    notifications = [
        EmailNotification("plant.manager@example.com"),
        SMSNotification("+1-555-0100"),
        TeamsNotification("Operations Channel"),
    ]
    for notification in notifications:
        print(f"- {notification.send('Maintenance workflow updated.')}")

    dashboard_data = generate_dashboard_data(equipment_list)
    output_path = Path(__file__).parent / "dashboard_data.json"
    output_path.write_text(json.dumps(dashboard_data, indent=4), encoding="utf-8")
    print(f"\nDashboard data exported to {output_path.name}")


if __name__ == "__main__":
    main()
