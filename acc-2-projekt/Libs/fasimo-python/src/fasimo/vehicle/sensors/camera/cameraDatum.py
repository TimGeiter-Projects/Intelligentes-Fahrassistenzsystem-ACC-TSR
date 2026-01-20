from numpy.typing import NDArray

class CameraDatum:

    def __init__(self, bgr_data:NDArray|None=None):
        self.bgr_data = bgr_data
    