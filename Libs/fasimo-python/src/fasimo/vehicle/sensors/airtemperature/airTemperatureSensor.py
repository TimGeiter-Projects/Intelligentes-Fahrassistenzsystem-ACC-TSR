from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.airtemperature import AirTemperatureDatum

class AirTemperatureSensor(Sensor):

    def datatype(self) -> type:
        return AirTemperatureDatum
    