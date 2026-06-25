"""Engineer model for assigning and maintaining equipment."""

from __future__ import annotations

from equipment import Equipment


class Engineer:
    """Represents an engineer responsible for equipment objects."""

    def __init__(self, engineer_id: str, name: str) -> None:
        self.engineer_id = engineer_id
        self.name = name
        self.assigned_equipment: list[Equipment] = []

    def assign_equipment(self, equipment: Equipment) -> None:
        """Assign an equipment object to this engineer."""
        self.assigned_equipment.append(equipment)

    def perform_maintenance_on_assigned_equipment(self) -> list[str]:
        """Perform maintenance on every assigned equipment item."""
        maintenance_results = []
        for equipment in self.assigned_equipment:
            maintenance_results.append(equipment.perform_maintenance())
        return maintenance_results

    def display_assignments(self) -> str:
        """Return a readable assignment summary."""
        if not self.assigned_equipment:
            return f"{self.name} has no assigned equipment."

        equipment_names = ", ".join(
            equipment.name for equipment in self.assigned_equipment
        )
        return f"{self.name} is assigned to: {equipment_names}"
