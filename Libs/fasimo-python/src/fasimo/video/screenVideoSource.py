from typing import Tuple
from numpy.typing import NDArray
from numpy import array, expand_dims, uint8
from cv2 import cvtColor, COLOR_BGRA2BGR
from .videoImageSource import VideoImageSource

ScreenVideoSourceBox = Tuple[int, int, int, int] # top, left, width, height px

class ScreenVideoSource(VideoImageSource):

    def __init__(self, box:ScreenVideoSourceBox):
        from mss import mss # import only when necessary
        self.box:ScreenVideoSourceBox = {
            "left":   box[0],
            "top":    box[1],
            "width":  box[2],
            "height": box[3]
        }
        self._make_mss = mss
        self.sct:mss = None

    def open(self) -> None:
        if self.sct is None and self._make_mss is not None:
            self.sct = self._make_mss()

    def close(self) -> None:
        if self.sct is not None:
            self.sct = None
    
    def read(self) -> NDArray:
        if self.sct is not None and self.box is not None:
            grab_data = self.sct.grab(self.box)
            bgra8 = array(grab_data, dtype=uint8)
            bgr8 = cvtColor(bgra8, COLOR_BGRA2BGR)
            return expand_dims(bgr8, axis=0)
        return None
