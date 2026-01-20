from abc import abstractmethod
from ..components import Component

class System(Component):

    @abstractmethod
    def compute(self) -> None:
        raise NotImplementedError()
