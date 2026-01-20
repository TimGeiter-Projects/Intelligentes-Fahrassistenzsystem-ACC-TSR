from ..sensor import Sensor
from .radardistanceDatum import RadarDistanceDatum

class RadarDistanceSensor(Sensor):

    def datatype(self) -> type:
        return RadarDistanceDatum
    