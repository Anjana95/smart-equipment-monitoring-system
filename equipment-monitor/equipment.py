"""Equipment models for the Smart Equipment Monitoring System."""

from abc import ABC, abstractmethod


class Equipment(ABC):
    """Abstract base class for all monitored industrial equipment."""

    def __init__(
        self,
        equipment_id: str,
        name: str,
        location: str,
        status: str = "Healthy",
    ) -> None:
        self.equipment_id = equipment_id
        self.name = name
        self.location = location
        self.__status = status

    def get_status(self) -> str:
        """Return the current equipment status."""
        return self.__status

    def set_status(self, status: str) -> None:
        """Update the equipment status with a small validation rule."""
        allowed_statuses = {"Healthy", "Warning", "Fault", "Maintenance"}
        if status not in allowed_statuses:
            raise ValueError(f"Status must be one of: {', '.join(sorted(allowed_statuses))}")
        self.__status = status

    @abstractmethod
    def perform_maintenance(self) -> str:
        """Perform equipment-specific maintenance."""

    def display_details(self) -> str:
        """Return a readable equipment summary."""
        return (
            f"{self.name} ({self.equipment_id}) - "
            f"Location: {self.location}, Status: {self.get_status()}"
        )


class Pump(Equipment):
    """Pump equipment with pump-specific maintenance behavior."""

    def perform_maintenance(self) -> str:
        self.set_status("Maintenance")
        return f"{self.name}: Inspect seals, check pressure, and lubricate bearings."


class Valve(Equipment):
    """Valve equipment with valve-specific maintenance behavior."""

    def perform_maintenance(self) -> str:
        self.set_status("Maintenance")
        return f"{self.name}: Test actuator response and repair valve alignment."


class Sensor(Equipment):
    """Sensor equipment with sensor-specific maintenance behavior."""

    def perform_maintenance(self) -> str:
        self.set_status("Maintenance")
        return f"{self.name}: Calibrate readings and verify signal accuracy."
