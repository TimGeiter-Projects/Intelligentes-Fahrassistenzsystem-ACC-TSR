from typing import Any, Dict
from numpy.random import normal
from .odometerDatum import OdometerDatum
from .odometerSensor import OdometerSensor

class OdometerDummy(OdometerSensor):

    def __init__(self, datum:OdometerDatum|None = None):
        super().__init__()
        self.state = OdometerDatum()
        self.default = datum if datum is not None else OdometerDatum(0.0)

    def read(self) -> OdometerDatum:
        return OdometerDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def compute(self) -> None:
        
        # dynamic distance (additive noise)
        noise_dist = abs(normal(loc=0, scale=0.001, size=1)[0])
        self.state.distance_in_m = self.default.distance_in_m + float(noise_dist)
