from ..sensor import Sensor
from .weatherDatum import WeatherDatum

class WeatherSensor(Sensor):

    def datatype(self) -> type:
        return WeatherDatum
