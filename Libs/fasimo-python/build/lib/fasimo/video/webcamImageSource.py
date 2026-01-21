from .videoImageSource import VideoImageSource

class WebcamImageSource(VideoImageSource):

    def __init__(self, camID:int=0):
        videodev:str = f"/dev/video{camID}"
        super().__init__(videodev, False, False)
    