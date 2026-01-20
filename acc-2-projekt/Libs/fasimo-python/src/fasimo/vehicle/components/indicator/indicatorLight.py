from abc import abstractmethod
from fasimo.vehicle.components import Component

class IndicatorLight(Component):
    
    @abstractmethod
    def is_turned_on(self) -> bool:
        raise NotImplementedError
    
    @abstractmethod
    def turn_on(self) -> None:
        raise NotImplementedError
    
    @abstractmethod
    def turn_off(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_name(self) -> str:
        raise NotImplementedError
    
    @abstractmethod
    def get_abrv(self) -> str:
        raise NotImplementedError
    
    def report(self) -> str:
        return "StatusIndicatorLight base class"
