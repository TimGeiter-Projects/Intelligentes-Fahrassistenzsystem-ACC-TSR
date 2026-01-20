from fasimo.vehicle.sensors.camera import CameraSensor, CameraDatum
from fasimo.extras.videosim import VideosimCapability

class VideosimCamera(CameraSensor):

    def __init__(self):
        super().__init__()
        self.videosim:VideosimCapability|None = None
        self.datum:CameraDatum = CameraDatum()

    def hook(self, vehicle: "Vehicle") -> None:
        if self.videosim is None:
            self.videosim = vehicle.platform.get_capability(VideosimCapability)
            
    def release(self):
        self.videosim = None

    def read(self) -> CameraDatum:
        return self.datum

    def compute(self) -> None:
        if self.videosim and self.videosim.current_frame is not None:
            self.datum.bgr_data = self.videosim.current_frame
