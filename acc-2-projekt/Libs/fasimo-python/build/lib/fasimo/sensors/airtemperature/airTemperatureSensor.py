from ..sensor import Sensor
from .airTemperatureDatum import AirTemperatureDatum

class AirTemperatureSensor(Sensor):

    def report(self) -> str:
        return "AirTemperatureSensor Base Class"
    
    def datatype(self) -> type:
        return AirTemperatureDatum
    