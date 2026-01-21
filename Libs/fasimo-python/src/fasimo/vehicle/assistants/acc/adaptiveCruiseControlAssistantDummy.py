from typing import Any, Mapping
from fasimo.vehicle.odd import ODD, EVERYWHERE
from fasimo.vehicle.assistants.acc import ACCAssistant

class ACCAssistantDummy(ACCAssistant):

    def __init__(self, odd:ODD|None = None):
        super().__init__(odd if odd is not None else EVERYWHERE)
        self._active = False
        self._target_speed = None

    def is_active(self) -> bool:
        return self._active 
    
    def set_active(self, active: bool) -> None:
        self._active = active

    def set_target_speed(self, speed_kmh: float) -> None:
        self._target_speed = speed_kmh

    def get_target_speed(self) -> float:
        return self._target_speed

    def update(self, **kwargs) -> Mapping[str, Any]:
        return {}