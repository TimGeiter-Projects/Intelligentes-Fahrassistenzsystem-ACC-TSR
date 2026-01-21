from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.gps import GPSDatum

class GPSSensor(Sensor):

    def datatype(self) -> type:
        return GPSDatum
    