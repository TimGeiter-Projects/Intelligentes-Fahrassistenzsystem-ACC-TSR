from fasimo.vehicle.sensors.camera import CameraSensor, CameraDatum
from fasimo.video import ScreenVideoSource, ScreenVideoSourceBox

class SilabCamera(CameraSensor):

    def __init__(self, box:ScreenVideoSourceBox=(0, 0, 1920, 1080)):
        super().__init__()
        self.box:ScreenVideoSourceBox = box 
        self.source:ScreenVideoSource = ScreenVideoSource(box)
        self.datum:CameraDatum = CameraDatum()

    def hook(self, vehicle: "Vehicle") -> None:
        if self.source is not None:
            self.source.open()
            
    def release(self):
        if self.source is not None:
            self.source.close()

    def read(self) -> CameraDatum:
        return self.datum

    def compute(self) -> None:
        if self.source:
            self.datum.bgr_data = self.source.read()
