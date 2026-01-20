from ..sensor import Sensor
from .precipitationDatum import PrecipitationDatum

class PrecipitationSensor(Sensor):

    def report(self) -> str:
        return "PrecipitationSensor Base Class"
    
    def datatype(self) -> type:
        return PrecipitationDatum
    