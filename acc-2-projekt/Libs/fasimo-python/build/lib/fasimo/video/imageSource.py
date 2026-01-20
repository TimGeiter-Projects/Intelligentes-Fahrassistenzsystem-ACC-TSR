from abc import ABC, abstractmethod
from numpy.typing import NDArray

class ImageSource(ABC):
    
    def __init__(self):
        self.width = None
        self.height = None
    
    @abstractmethod
    def open(self) -> None:
        raise NotImplemented()
    
    @abstractmethod
    def read(self) -> NDArray:
        raise NotImplemented()
    
    @abstractmethod
    def close(self) -> None:
        raise NotImplemented()
    
    def exposure_time(self, time_in_s:float) -> None:
        pass
    
    def exposure_auto(self) -> None:
        pass
