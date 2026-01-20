from abc import abstractmethod
from typing import Any
from fasimo.vehicle import System

class Sensor(System):

    @abstractmethod
    def read(self) -> Any:
        raise NotImplementedError()
    
    def write(self, data:Any) -> bool:
        return False

    @abstractmethod
    def datatype(self) -> type:
        raise NotImplementedError()

    def hook(self, vehicle: "Vehicle") -> None:
        pass

    def release(self):
        return super().release()
    