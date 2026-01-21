from numpy.typing import NDArray
from ..platform.caps.flask import FlaskMJPEGStream
from .imageSink import ImageSink

class MJPEGVideoSink(ImageSink):

    def __init__(self, stream:FlaskMJPEGStream):
        self.stream:FlaskMJPEGStream = stream

    def launch(self) -> None: 
        pass

    def publish(self, bgr8:NDArray) -> None:
        if self.stream is not None:
            self.stream.publish(bgr8)

    def shutdown(self) -> None:
        if self.stream is not None:
            self.stream.stop()
