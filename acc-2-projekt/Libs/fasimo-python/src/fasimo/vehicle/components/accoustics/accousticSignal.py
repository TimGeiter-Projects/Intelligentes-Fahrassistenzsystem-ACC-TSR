from abc import abstractmethod
from fasimo.vehicle.components import Component

class AccousticSignal(Component):

    @abstractmethod
    def play_tor_sound(self) -> None:
        raise NotImplementedError
    
    @abstractmethod
    def play_warning_sound(self) -> None:
        raise NotImplementedError
    
    @abstractmethod
    def play_notification_sound(self) -> None:
        raise NotImplementedError

    def release(self):
        pass

    def report(self) -> str:
        return "AccousticSignal base class"