from typing import Any, Dict
from time import time
from numpy.random import normal
from .gpsDatum import GPSDatum
from .gpsSensor import GPSSensor

class GPSDummy(GPSSensor):

    def __init__(self, datum:GPSDatum|None=None):
        super().__init__()
        self.state = GPSDatum()
        self.default = datum if datum is not None else GPSDatum(
            latitude=49.768411,
            longitude=6.628310)

    def read(self) -> GPSDatum:
        return GPSDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def compute(self) -> None:
        
        # dynamic time (uses default as time offset)
        dynamic_time = time()

        # dynamic elevation, longitude, latitude (additive noise)
        noise_elev = abs(normal(loc=0, scale=1, size=1)[0])
        noise_lon  = normal(loc=0, scale=0.001, size=1)[0]
        noise_lat  = normal(loc=0, scale=0.001, size=1)[0]

        self.state.time      = self.default.time      + float(dynamic_time)
        self.state.elevation = self.default.elevation + float(noise_elev)
        self.state.longitude = self.default.longitude + float(noise_lon)
        self.state.latitude  = self.default.latitude  + float(noise_lat)