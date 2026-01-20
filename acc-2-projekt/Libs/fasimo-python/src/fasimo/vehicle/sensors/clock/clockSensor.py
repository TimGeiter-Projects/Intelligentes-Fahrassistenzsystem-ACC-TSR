from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.clock import ClockDatum

class ClockSensor(Sensor):

    def datatype(self) -> type:
        return ClockDatum
    