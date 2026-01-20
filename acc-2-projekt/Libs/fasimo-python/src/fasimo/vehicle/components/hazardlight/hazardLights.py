from abc import abstractmethod
from fasimo.vehicle.components import Component

class HazardLights(Component):

    @abstractmethod
    def is_turned_on(self) -> bool:
        raise NotImplementedError
    
    @abstractmethod
    def turn_on(self) -> None:
        raise NotImplementedError
    
    @abstractmethod
    def turn_off(self) -> None:
        raise NotImplementedError

    def release(self):
        pass

    def report(self) -> str:
        return "HazardLights base class"
