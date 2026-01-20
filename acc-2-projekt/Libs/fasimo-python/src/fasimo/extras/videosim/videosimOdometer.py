from fasimo.vehicle.sensors.odometer import OdometerSensor, OdometerDatum
from fasimo.extras.videosim import VideosimCapability

class VideosimOdometer(OdometerSensor):

    def __init__(self):
        super().__init__()
        self.videosim:VideosimCapability|None = None
        self.distance = 0.0

    def hook(self, vehicle: "Vehicle") -> None:
        if self.videosim is None:
            self.videosim = vehicle.platform.get_capability(VideosimCapability)
            
    def release(self):
        self.videosim = None

    def read(self) -> OdometerDatum:
        return OdometerDatum(self.distance)

    def compute(self) -> None:
        if self.videosim is not None:
            self.distance = self.videosim.current_distance
