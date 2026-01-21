from typing import Any, Dict
from math import inf
from numpy.random import normal
from .lidardistanceDatum import LidarDistanceDatum
from .lidardistanceSensor import LidarDistanceSensor

class LidarDistanceDummy(LidarDistanceSensor):

    def __init__(self, datum:LidarDistanceDatum|None = None):
        super().__init__()
        self.state = LidarDistanceDatum()
        self.default = datum if datum is not None else LidarDistanceDatum(inf)

    def read(self) -> LidarDistanceDatum:
        return LidarDistanceDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def compute(self) -> None:
        
        # dynamic distance (additive noise)
        noise_dist = abs(normal(loc=0, scale=0.001, size=1)[0])
        self.state.distance_in_m = self.default.distance_in_m + float(noise_dist)
