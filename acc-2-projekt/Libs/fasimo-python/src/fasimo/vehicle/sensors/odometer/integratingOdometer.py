from typing import Any, Dict
from time import time
from fasimo.vehicle.sensors.tachometer import TachometerSensor
from fasimo.vehicle.sensors.odometer import OdometerDatum, OdometerSensor

class IntegratingOdometer(OdometerSensor):
    """Odometer that integrates the vehicle speed
    Bypasses vehicle dependency graph and integrates the speed
    reported by 'tachometer' if such a systems is a tachometerSensor system

    Args:
        OdometerSensor (_type_): _description_
    """

    def __init__(self, datum:OdometerDatum|None = None):
        super().__init__()
        self.vehicle = None
        self.lasttime = None
        self.state = OdometerDatum()
        self.default = datum if datum is not None else OdometerDatum(0.0)

    def hook(self, vehicle: "Vehicle") -> None:
        super().hook(vehicle)
        self.vehicle = vehicle

    def release(self):
        self.vehicle = None
        super().release()
    
    def read(self) -> OdometerDatum:
        return OdometerDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def compute(self) -> None:
        if self.vehicle is None:
            return
                        
        sys = self.vehicle.get_system("tachometer")
        if sys is not None and isinstance(sys, TachometerSensor):
            
            if self.lasttime is None:
                self.lasttime = time()
                return
                    
            dT = time() - self.lasttime
            self.lasttime = time()
            
            v = sys.read().speed_in_kmh / 3.6 # v in m/s
            
            dX = dT * v # change in position
            self.state.distance_in_m += dX # integrate to obtain total distance
        
        else:
            self.state.distance_in_m = 0.0