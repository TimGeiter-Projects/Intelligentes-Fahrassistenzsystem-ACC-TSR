import numpy as np
from .imageDisplay import ImageDisplay

class ImageDisplayDummy(ImageDisplay):

    def __init__(self, width:int, height:int):
        super().__init__()
        self._width = width
        self._height = height
        self._framebuffer = np.zeros((height, width, 3), dtype=np.uint8)

    def report(self):
        return "ImageDisplayDummy (width={}, height={})".format(self._width, self._height)

    def get_width(self) -> int:
        return self._width
    
    def get_height(self) -> int:
        return self._height
    
    def get_framebuffer(self) -> np.ndarray:
        return self._framebuffer
    
    def show(self) -> None:
        pass
