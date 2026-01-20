from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.weather import WeatherDatum

class WeatherSensor(Sensor):

    def datatype(self) -> type:
        return WeatherDatum
