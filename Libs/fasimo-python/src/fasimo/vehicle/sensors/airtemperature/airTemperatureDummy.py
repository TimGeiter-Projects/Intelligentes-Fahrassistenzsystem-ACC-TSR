from typing import Any, Dict, Optional
from fasimo.vehicle.sensors.airtemperature import AirTemperatureDatum, AirTemperatureSensor

class AirTemperatureDummy(AirTemperatureSensor):

    def __init__(self, datum:Optional[AirTemperatureDatum]=None):
        super().__init__()
        self.default = datum if datum is not None else AirTemperatureDatum(20.0)

    def read(self) -> AirTemperatureDatum:
        return AirTemperatureDatum(orig=self.default)
    
    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def report(self) -> str:
        return "AirTemperatureDummy Sensor"

    def compute(self) -> None:
        pass
