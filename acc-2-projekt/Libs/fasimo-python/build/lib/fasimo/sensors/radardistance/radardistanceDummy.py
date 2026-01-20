from typing import Any, Dict
from math import inf
from numpy.random import normal
from .radardistanceDatum import RadarDistanceDatum
from .radardistanceSensor import RadarDistanceSensor

class RadarDistanceDummy(RadarDistanceSensor):

    def __init__(self, datum:RadarDistanceDatum|None = None):
        super().__init__()
        self.state = RadarDistanceDatum()
        self.default = datum if datum is not None else RadarDistanceDatum(inf)

    def read(self) -> RadarDistanceDatum:
        return RadarDistanceDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def compute(self) -> None:
        
        # dynamic distance (additive noise)
        noise_dist = abs(normal(loc=0, scale=0.001, size=1)[0])
        self.state.distance_in_m = self.default.distance_in_m + float(noise_dist)
