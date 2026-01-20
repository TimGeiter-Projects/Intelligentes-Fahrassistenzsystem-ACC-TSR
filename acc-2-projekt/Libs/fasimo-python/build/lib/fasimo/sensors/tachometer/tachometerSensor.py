from ..sensor import Sensor
from .tachometerDatum import TachometerDatum

class TachometerSensor(Sensor):

    def report(self) -> str:
        return "TachometerSensor Base Class"
    
    def datatype(self) -> type:
        return TachometerDatum
    