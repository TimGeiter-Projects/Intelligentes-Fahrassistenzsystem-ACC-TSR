from time import time
from fasimo.vehicle.odd import EVERYWHERE
from fasimo.vehicle.assistants.acc import ACCAssistant
from fasimo.extras.videosim import VideosimCapability

class VideosimACC(ACCAssistant):

    def __init__(self, ):
        super().__init__(EVERYWHERE)
        self.videosim:VideosimCapability|None = None
        self.last_time:float|None = None
        self._active = False
        self._target_speed:float = 0.0

    def hook(self, vehicle: "Vehicle") -> None:
        super().hook(vehicle)
        if self.videosim is None:
            self.videosim = vehicle.platform.get_capability(VideosimCapability)
            
    def release(self):
        super().release()
        self.videosim = None

    def is_active(self) -> bool:
        return self._active 
    
    def set_active(self, active: bool) -> None:
        self._active = active

    def set_target_speed(self, speed_kmh: float) -> None:
        self._target_speed = speed_kmh 
        print("set ", self._target_speed)

    def get_target_speed(self) -> float:
        return self._target_speed
    
    def _accel_curve(self, v:float) -> float:
        s = -0.003 * (v - 60) * (v - 60) + 15 # acceleration curve: velocity kmh -> acceleration in kmh/s
        return max(1, s) # at least 1 kmh / s
    
    def _deccel_curve(self, v:float) -> float:
        return -30
    
    def update(self, **kwargs) -> None:
        
        # calculate dT
        dT = time() - self.last_time if self.last_time is not None else 0.0
        self.last_time = time()

        # calculate dV, adjust videosim speed
        if self.videosim is not None and self._active is True:
            deviation = self._target_speed - self.videosim.current_speed
            if deviation > 0:
                accel = self._accel_curve(self.videosim.current_speed)
            else:
                accel = self._deccel_curve(self.videosim.current_speed)
            dV = min(deviation, accel) * dT
            self.videosim.current_speed += dV
