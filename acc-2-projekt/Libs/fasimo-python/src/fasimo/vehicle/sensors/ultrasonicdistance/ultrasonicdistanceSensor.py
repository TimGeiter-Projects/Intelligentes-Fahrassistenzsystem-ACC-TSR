from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.ultrasonicdistance import UltrasonicDistanceDatum

class UltrasonicDistanceSensor(Sensor):

    def datatype(self) -> type:
        return UltrasonicDistanceDatum
    