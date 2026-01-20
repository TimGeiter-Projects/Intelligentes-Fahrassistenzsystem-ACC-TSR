from ..sensor import Sensor
from .cameraDatum import CameraDatum

class CameraSensor(Sensor):

    def report(self) -> str:
        return "CameraSensor Base Class"
    
    def datatype(self) -> type:
        return CameraDatum
    