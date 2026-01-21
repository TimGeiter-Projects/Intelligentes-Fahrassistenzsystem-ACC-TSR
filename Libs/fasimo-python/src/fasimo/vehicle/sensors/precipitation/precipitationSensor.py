from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.precipitation import PrecipitationDatum

class PrecipitationSensor(Sensor):

    def datatype(self) -> type:
        return PrecipitationDatum
    