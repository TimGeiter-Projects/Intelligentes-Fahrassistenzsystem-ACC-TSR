from fasimo.vehicle.sensors.tachometer import TachometerSensor, TachometerDatum
from fasimo.extras.videosim.videosimCapability import VideosimCapability

class VideosimTachometer(TachometerSensor):

    def __init__(self):
        super().__init__()
        self.videosim:VideosimCapability|None = None
        self.speed:float = 0.0

    def hook(self, vehicle: "Vehicle") -> None:
        if self.videosim is None:
            self.videosim = vehicle.platform.get_capability(VideosimCapability)
            
    def release(self):
        self.videosim = None

    def read(self) -> TachometerDatum:
        return TachometerDatum(speed_in_kmh=self.speed)

    def compute(self) -> None:
        if self.videosim is not None:
            self.speed = self.videosim.current_speed
