import numpy as np
from fasimo.video import ImageSink
from fasimo.vehicle.components.display import ImageDisplay

class ImageDisplaySink(ImageDisplay):

    def __init__(self, sink:ImageSink, width:int, height:int):
        super().__init__()
        self._sink = sink
        self._width = width
        self._height = height
        self._framebuffer = np.zeros((height, width, 3), dtype=np.uint8)

    def get_width(self) -> int:
        return self._width
    
    def get_height(self) -> int:
        return self._height
    
    def get_framebuffer(self) -> np.ndarray:
        return self._framebuffer

    def compute(self):
        self._sink.publish(self._framebuffer)