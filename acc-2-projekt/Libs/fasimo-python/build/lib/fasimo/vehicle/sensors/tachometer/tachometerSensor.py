from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.tachometer import TachometerDatum

class TachometerSensor(Sensor):

    def report(self) -> str:
        return "TachometerSensor Base Class"
    
    def datatype(self) -> type:
        return TachometerDatum
