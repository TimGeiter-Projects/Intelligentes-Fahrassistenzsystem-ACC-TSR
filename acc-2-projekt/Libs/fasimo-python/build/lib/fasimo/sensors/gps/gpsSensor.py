from ..sensor import Sensor
from .gpsDatum import GPSDatum

class GPSSensor(Sensor):

    def datatype(self) -> type:
        return GPSDatum
    