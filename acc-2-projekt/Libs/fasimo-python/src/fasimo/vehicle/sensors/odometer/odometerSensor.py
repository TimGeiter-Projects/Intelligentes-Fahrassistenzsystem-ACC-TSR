from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.odometer import OdometerDatum

class OdometerSensor(Sensor):

    def datatype(self) -> type:
        return OdometerDatum
    