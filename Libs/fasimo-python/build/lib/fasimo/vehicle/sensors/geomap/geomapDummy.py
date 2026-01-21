from typing import Any, Dict
from fasimo.vehicle.sensors.geomap import GeomapDatum, GeomapSensor

class GeomapDummy(GeomapSensor):

    def __init__(self, datum:GeomapDatum|None = None):
        super().__init__()
        self.state = GeomapDatum()

    def read(self) -> GeomapDatum:
        return GeomapDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.state.update_from_dict(data)
            return True
        return False

    def compute(self) -> None:
        pass
