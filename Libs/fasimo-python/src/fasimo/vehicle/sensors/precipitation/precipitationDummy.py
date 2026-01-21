from typing import Optional, Any, Dict
from numpy.random import normal
from fasimo.vehicle.sensors.precipitation import PrecipitationDatum, PrecipitationSensor

class PrecipitationDummy(PrecipitationSensor):

    def __init__(self, datum:Optional[PrecipitationDatum]=None):
        super().__init__()
        self.state = PrecipitationDatum(0.0)
        self.default = datum if datum is not None else PrecipitationDatum(0.0)

    def read(self) -> PrecipitationDatum:
        return PrecipitationDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def compute(self) -> None:
        noise_precipitation = abs(normal(loc=0, scale=0.01, size=1)[0])
        self.state.precipitation_in_mmh = self.default.precipitation_in_mmh + noise_precipitation