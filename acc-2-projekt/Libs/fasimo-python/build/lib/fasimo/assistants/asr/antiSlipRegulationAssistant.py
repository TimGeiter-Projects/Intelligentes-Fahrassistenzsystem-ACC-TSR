from abc import abstractmethod
from ...vehicle import VehicleSetup
from ...adas import ADAS, ODD

# AntiSlipRegulation
class ASRAssistant(ADAS):

    def __init__(self, odd:ODD):
        super().__init__(VehicleSetup(), VehicleSetup(), odd)

    @abstractmethod
    def is_active(self) -> bool:
        raise NotImplementedError()
    
    @abstractmethod
    def set_active(self, active: bool) -> None:
        raise NotImplementedError()
