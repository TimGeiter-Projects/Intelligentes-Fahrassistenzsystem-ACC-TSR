from fasimo.vehicle.sensors import Sensor
from fasimo.vehicle.sensors.geomap import GeomapDatum

class GeomapSensor(Sensor):

    def datatype(self) -> type:
        return GeomapDatum
