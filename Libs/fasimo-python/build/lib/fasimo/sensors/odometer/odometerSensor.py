from ..sensor import Sensor
from .odometerDatum import OdometerDatum

class OdometerSensor(Sensor):

    def report(self) -> str:
        return "OdometerSensor Base Class"
    
    def datatype(self) -> type:
        return OdometerDatum
    