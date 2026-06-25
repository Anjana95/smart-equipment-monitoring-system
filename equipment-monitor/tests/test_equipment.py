"""Unit tests for the Smart Equipment Monitoring System."""

import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from engineer import Engineer
from equipment import Pump
from maintenance import MaintenanceRequest


class TestEquipmentMonitoringSystem(unittest.TestCase):
    """Beginner-friendly tests for the main project behavior."""

    def test_equipment_status_update(self) -> None:
        pump = Pump("P-100", "Pump A", "Boiler Room", "Healthy")

        pump.set_status("Warning")

        self.assertEqual(pump.get_status(), "Warning")

    def test_maintenance_method_exists(self) -> None:
        pump = Pump("P-100", "Pump A", "Boiler Room", "Healthy")

        result = pump.perform_maintenance()

        self.assertIn("Inspect seals", result)
        self.assertEqual(pump.get_status(), "Maintenance")

    def test_engineer_assignment(self) -> None:
        engineer = Engineer("E-001", "Ava Johnson")
        pump = Pump("P-100", "Pump A", "Boiler Room", "Healthy")

        engineer.assign_equipment(pump)

        self.assertEqual(len(engineer.assigned_equipment), 1)
        self.assertEqual(engineer.assigned_equipment[0].name, "Pump A")

    def test_maintenance_request_creation(self) -> None:
        engineer = Engineer("E-001", "Ava Johnson")
        pump = Pump("P-100", "Pump A", "Boiler Room", "Healthy")

        request = MaintenanceRequest("MR-001", pump, engineer, "High")

        self.assertEqual(request.request_id, "MR-001")
        self.assertEqual(request.equipment, pump)
        self.assertEqual(request.engineer, engineer)
        self.assertEqual(request.priority, "High")
        self.assertEqual(request.status, "Created")


if __name__ == "__main__":
    unittest.main()
