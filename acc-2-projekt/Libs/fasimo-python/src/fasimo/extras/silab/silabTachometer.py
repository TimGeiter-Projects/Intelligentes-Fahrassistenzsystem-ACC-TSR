from typing import Any
from math import cos
from time import time
from fasimo.vehicle.sensors.tachometer import TachometerDatum, TachometerSensor
from fasimo.extras.silab.silabCapability import SilabCapability

class SilabTachometer(TachometerSensor):
    
    def __init__(self):
        super().__init__()
        self.silab = None
        self.speed = None
        
    def hook(self, vehicle: "Vehicle") -> None:
        if self.silab is None:
            self.silab = vehicle.platform.get_capability(SilabCapability)
            conn = self.silab.get_connection()
            conn.add_send_format("vTarget", "Automation.vTarget", "float")
            conn.add_recv_format("v_kmh", "VDyn.v_kmh", "float")
            conn.add_send_value("vTarget", 0.0)

    def release(self):
        self.silab = None
    
    def read(self) -> TachometerDatum:
        return TachometerDatum(speed_in_kmh=self.speed)

    def write(self, data:Any) -> bool:
        return False

    def compute(self) -> None:
        if self.silab is not None:

            spd = 10 + (cos(time() / 2) + 1) * 20
            self.silab.get_connection().add_send_value("vTarget", float(spd))

            recdata = self.silab.last_received()
            if "v_kmh" in recdata:
                self.speed = recdata["v_kmh"]
