from ..sensor import Sensor
from .clockDatum import ClockDatum

class ClockSensor(Sensor):

    def datatype(self) -> type:
        return ClockDatum
    