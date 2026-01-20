from typing import Any, Mapping
from fasimo.vehicle.assistants.acc import ACCAssistant
from fasimo.extras.silab import SilabConnection
from fasimo.vehicle import ODD

class SilabACCAssistant(ACCAssistant):
    def __init__(self, conn: SilabConnection, odd: ODD):
        super().__init__(odd)
        self._conn = conn
        self._active = False
        self.target_speed_kmh = 0.0

        self._conn.add_send_format("target_speed_kmh", "Automation.vTarget", "float")
        self._conn.add_send_format("automation_active", "Automation.Activate", "byte")

    def set_target_speed(self, speed_kmh: float) -> None:
        self.target_speed_kmh = speed_kmh

        self._conn.add_send_value("target_speed_kmh", self.target_speed_kmh)

    def set_active(self, active: bool) -> None:
        self._active = active

        self._conn.add_send_value("automation_active", self._active)

    def is_active(self) -> bool:
        return self._active

    def update(self, **kwargs) -> Mapping[str, Any]:
        return {}
