"""Maintenance request model for equipment work orders."""

from engineer import Engineer
from equipment import Equipment


class MaintenanceRequest:
    """Represents a maintenance request linking equipment and an engineer."""

    def __init__(
        self,
        request_id: str,
        equipment: Equipment,
        engineer: Engineer,
        priority: str = "Medium",
    ) -> None:
        self.request_id = request_id
        self.equipment = equipment
        self.engineer = engineer
        self.priority = priority
        self.status = "Created"

    def open_request(self) -> str:
        """Open the request and mark the equipment for maintenance."""
        self.status = "Open"
        self.equipment.set_status("Maintenance")
        return (
            f"Request {self.request_id} opened for {self.equipment.name}. "
            f"Assigned engineer: {self.engineer.name}. Priority: {self.priority}."
        )

    def close_request(self) -> str:
        """Close the request and mark the equipment as healthy."""
        self.status = "Closed"
        self.equipment.set_status("Healthy")
        return f"Request {self.request_id} closed. {self.equipment.name} is now Healthy."
