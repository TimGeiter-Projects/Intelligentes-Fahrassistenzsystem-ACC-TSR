from abc import abstractmethod
from numpy.typing import NDArray
from fasimo.vehicle.components import Component

class ImageDisplay(Component):

    @abstractmethod
    def get_width(self) -> int:
        raise NotImplementedError
    
    @abstractmethod
    def get_height(self) -> int:
        raise NotImplementedError
    
    @abstractmethod
    def get_framebuffer(self) -> NDArray:
        raise NotImplementedError

    def report(self):
        return "Image Display base class"