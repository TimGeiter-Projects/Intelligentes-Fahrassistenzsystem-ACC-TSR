from typing import Any, Dict
from math import inf
from numpy.random import normal
from .ultrasonicdistanceDatum import UltrasonicDistanceDatum
from .ultrasonicdistanceSensor import UltrasonicDistanceSensor

class UltrasonicDistanceDummy(UltrasonicDistanceSensor):

    def __init__(self, datum:UltrasonicDistanceDatum|None = None):
        super().__init__()
        self.state = UltrasonicDistanceDatum()
        self.default = datum if datum is not None else UltrasonicDistanceDatum(inf)

    def read(self) -> UltrasonicDistanceDatum:
        return UltrasonicDistanceDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def compute(self) -> None:
        
        # dynamic distance (additive noise)
        noise_dist = abs(normal(loc=0, scale=0.001, size=1)[0])
        self.state.distance_in_m = self.default.distance_in_m + float(noise_dist)
