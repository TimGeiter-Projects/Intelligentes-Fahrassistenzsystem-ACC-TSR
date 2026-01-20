from ..sensor import Sensor
from .geomapDatum import GeomapDatum

class GeomapSensor(Sensor):

    def datatype(self) -> type:
        return GeomapDatum

    