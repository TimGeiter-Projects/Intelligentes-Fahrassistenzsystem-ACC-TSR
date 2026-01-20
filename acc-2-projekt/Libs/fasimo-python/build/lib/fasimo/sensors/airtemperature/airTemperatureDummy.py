import numpy as np
from .airTemperatureDatum import AirTemperatureDatum
from .airTemperatureSensor import AirTemperatureSensor

class AirTemperatureDummy(AirTemperatureSensor):

    def __init__(self, datum:AirTemperatureDatum):
        super().__init__()
        self.default = datum

    def read(self) -> AirTemperatureDatum:
        return self.default

    def report(self) -> str:
        return "AirTemperatureDummy Sensor"

    def compute(self) -> None:
        pass
