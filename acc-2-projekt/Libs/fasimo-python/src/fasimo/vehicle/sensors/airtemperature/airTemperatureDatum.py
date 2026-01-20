from __future__ import annotations
from typing import Optional

class AirTemperatureDatum:

    def __init__(self,
                 air_temperature_in_degC:float=20.0,
                 orig:Optional[AirTemperatureDatum] = None):
        if orig is not None:
            self.air_temperature_in_degC = orig.air_temperature_in_degC
        else:
            self.air_temperature_in_degC = air_temperature_in_degC

    def update_from_dict(self, data: dict):
        for key, value in data.items():
            if hasattr(self, key) and value is not None:
                setattr(self, key, value)
