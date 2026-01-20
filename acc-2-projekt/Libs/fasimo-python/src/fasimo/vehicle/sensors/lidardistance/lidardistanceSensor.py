from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.lidardistance import LidarDistanceDatum

class LidarDistanceSensor(Sensor):

    def datatype(self) -> type:
        return LidarDistanceDatum
    