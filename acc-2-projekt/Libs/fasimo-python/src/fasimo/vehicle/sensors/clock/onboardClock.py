from typing import Any, Dict
from time import time
from fasimo.vehicle.sensors.clock import ClockDatum, ClockSensor

class OnboardClock(ClockSensor):

    def __init__(self, datum:ClockDatum|None = None):
        super().__init__()
        self.offset:int = 0
        self.state = ClockDatum()

    def read(self) -> ClockDatum:
        return ClockDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            if "offset" in data:
                self.offset = int(data["offset"])
                return True
        return False

    def compute(self) -> None:
        self.state.seconds_after_epoch = self.offset + time()
