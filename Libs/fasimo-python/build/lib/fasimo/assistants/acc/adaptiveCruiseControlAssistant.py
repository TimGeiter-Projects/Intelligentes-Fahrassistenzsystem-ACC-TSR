from abc import abstractmethod
from ...vehicle import VehicleSetup
from ...adas import ADAS, ODD

# adaptive cruise control
class ACCAssistant(ADAS):

    def __init__(self, odd:ODD):
        super().__init__(VehicleSetup(), VehicleSetup(), odd)

    @abstractmethod
    def is_active(self) -> bool:
        raise NotImplementedError()
    
    @abstractmethod
    def set_active(self, active: bool) -> None:
        raise NotImplementedError()

    @abstractmethod
    def set_target_speed(self, speed_kmh: float) -> None:
        raise NotImplementedError()
    
    @abstractmethod
    def get_target_speed(self) -> float:
        raise NotImplementedError()
