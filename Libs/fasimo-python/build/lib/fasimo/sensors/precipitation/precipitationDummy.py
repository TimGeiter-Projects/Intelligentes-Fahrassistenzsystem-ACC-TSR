import numpy as np
from .precipitationDatum import PrecipitationDatum
from .precipitationSensor import PrecipitationSensor

class PrecipitationDummy(PrecipitationSensor):

    def __init__(self, datum:PrecipitationDatum):
        super().__init__()
        self.default = datum

    def read(self) -> PrecipitationDatum:
        return self.default

    def report(self) -> str:
        return "PrecipitationDummy Sensor"

    def compute(self) -> None:
        pass
