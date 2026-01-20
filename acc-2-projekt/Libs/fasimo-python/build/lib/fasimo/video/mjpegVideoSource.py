from numpy.typing import NDArray
from numpy import frombuffer, expand_dims, uint8
from cv2 import imdecode, IMREAD_COLOR
from urllib.request import urlopen
from .videoImageSource import VideoImageSource

class MJPEGVideoSource(VideoImageSource):

    """ Number of bytes to read from stream, trade fast reads vs. mem usage """
    READ_SIZE: int = 4096

    def __init__(self, url:str):
        self.url:str = url
        self.stream = None
        self.bytes = b''

    def open(self) -> None:
        if self.url is not None:
            self.stream = urlopen(self.url)

    def close(self) -> None:
        if self.stream is not None:
            self.stream.close()
    
    def read(self) -> NDArray:
        if self.stream is not None:
            while (chunk := self.stream.read(MJPEGVideoSource.READ_SIZE)) is not None:
                self.bytes += chunk                  # read data from stream
                a = self.bytes.find(b'\xff\xd8')     # marks frame start
                b = self.bytes.find(b'\xff\xd9')     # marks frame end

                # bytes contains a whole frame
                if a != -1 and b != -1:
                    jpg = self.bytes[a:b+2]
                    self.bytes = self.bytes[b+2:]
                    img = imdecode(frombuffer(jpg, dtype=uint8), IMREAD_COLOR)
                    return expand_dims(img, axis=0)
        return None
