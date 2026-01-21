from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.radardistance import RadarDistanceDatum

class RadarDistanceSensor(Sensor):

    def datatype(self) -> type:
        return RadarDistanceDatum
    