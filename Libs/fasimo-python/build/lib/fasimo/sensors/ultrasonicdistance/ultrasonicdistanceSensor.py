from ..sensor import Sensor
from .ultrasonicdistanceDatum import UltrasonicDistanceDatum

class UltrasonicDistanceSensor(Sensor):

    def datatype(self) -> type:
        return UltrasonicDistanceDatum
    