from typing import Any
from time import time
from fasimo.vehicle.sensors.clock import ClockDatum, ClockSensor

class OnboardClock(ClockSensor):

    def __init__(self, datum:ClockDatum|None = None):
        super().__init__()
        self.state = ClockDatum()

    def read(self) -> ClockDatum:
        return ClockDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        return False # dont support assignment

    def compute(self) -> None:
        self.state.seconds_after_epoch = time()
