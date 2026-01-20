from ..sensor import Sensor
from .lidardistanceDatum import LidarDistanceDatum

class LidarDistanceSensor(Sensor):

    def datatype(self) -> type:
        return LidarDistanceDatum
    