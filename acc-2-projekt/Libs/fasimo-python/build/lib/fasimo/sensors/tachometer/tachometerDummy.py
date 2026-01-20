from typing import Any, Dict
from numpy.random import normal
from .tachometerDatum import TachometerDatum
from .tachometerSensor import TachometerSensor

class TachometerDummy(TachometerSensor):

    def __init__(self, datum:TachometerDatum|None=None):
        super().__init__()
        self.state = TachometerDatum()
        self.default = datum if datum is not None else TachometerDatum(50.0)

    def read(self) -> TachometerDatum:
        return TachometerDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def report(self) -> str:
        return "TachometerDummy Sensor"

    def compute(self) -> None:

        # dynamic speed (additive noise)
        noise_dist = abs(normal(loc=0, scale=0.001, size=1)[0])
        self.state.speed_in_kmh = self.default.speed_in_kmh + float(noise_dist)
