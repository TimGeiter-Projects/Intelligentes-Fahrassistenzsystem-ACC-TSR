from typing import Any, Dict
from .geomapDatum import GeomapDatum
from .geomapSensor import GeomapSensor

class GeomapDummy(GeomapSensor):

    def __init__(self, datum:GeomapDatum|None = None):
        super().__init__()
        self.state = GeomapDatum()

    def read(self) -> GeomapDatum:
        return GeomapDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def compute(self) -> None:
        pass
