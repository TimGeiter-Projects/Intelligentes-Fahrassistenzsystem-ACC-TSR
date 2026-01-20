from fasimo.vehicle.sensors.camera import CameraSensor, CameraDatum
from fasimo.video import PylonImageSource

class FasimoCamera(CameraSensor):

    def __init__(self, camID:int=0):
        super().__init__()
        self.source:PylonImageSource = PylonImageSource(camID=camID)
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

class FasimoFrontCamera(FasimoCamera):
    
    def __init__(self):
        super().__init__(0)
        
class FasimoDriverCamera(FasimoCamera):
    
    def __init__(self):
        super().__init__(1)
