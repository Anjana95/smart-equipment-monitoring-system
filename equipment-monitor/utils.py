"""Helper functions for creating sample dashboard data."""

from __future__ import annotations

from engineer import Engineer
from equipment import Equipment, Pump, Sensor, Valve


def generate_sample_equipment() -> list[Equipment]:
    """Create sample equipment objects for the demo."""
    return [
        Pump("P-100", "Pump A", "Boiler Room", "Healthy"),
        Valve("V-200", "Valve B", "Processing Line 2", "Fault"),
        Sensor("S-300", "Sensor C", "Cooling Tower", "Warning"),
    ]


def generate_sample_engineers() -> list[Engineer]:
    """Create sample engineer objects for the demo."""
    return [
        Engineer("E-001", "Ava Johnson"),
        Engineer("E-002", "Noah Patel"),
    ]


def generate_dashboard_data(equipment_list: list[Equipment]) -> list[dict[str, str]]:
    """Convert equipment objects into JSON-friendly dashboard data."""
    return [
        {
            "equipment_id": equipment.equipment_id,
            "name": equipment.name,
            "location": equipment.location,
            "status": equipment.get_status(),
            "action": _get_action_label(equipment.get_status()),
        }
        for equipment in equipment_list
    ]


def _get_action_label(status: str) -> str:
    """Return a useful dashboard action label based on status."""
    if status == "Fault":
        return "Repair"
    if status == "Warning":
        return "Inspect"
    if status == "Maintenance":
        return "Review"
    return "Maintenance"
