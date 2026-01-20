from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.camera import CameraDatum

class CameraSensor(Sensor):

    def datatype(self) -> type:
        return CameraDatum
    