from abc import ABC, abstractmethod
from numpy.typing import NDArray

class ImageSink(ABC):
    
    def __init__(self):
        pass

    @abstractmethod
    def launch(self) -> None:
        raise NotImplementedError()
    
    @abstractmethod
    def publish(self, bgr8:NDArray) -> None:
        raise NotImplementedError()
    
    @abstractmethod
    def shutdown(self) -> None:
        raise NotImplementedError()
