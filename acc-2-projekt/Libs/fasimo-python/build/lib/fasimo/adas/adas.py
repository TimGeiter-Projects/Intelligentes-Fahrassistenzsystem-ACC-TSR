from abc import abstractmethod
from typing import Mapping, Any
from ..vehicle import Vehicle, VehicleSetup
from .odd import ODD
from .system import System

class ADAS(System):

    def __init__(self, inputs:VehicleSetup, outputs:VehicleSetup, odd:ODD):
        super().__init__()

        self.odd:ODD = odd

        self.requirements:VehicleSetup = VehicleSetup()
        self.requirements.join(inputs)
        self.requirements.join(outputs)

        self.link_inputs:VehicleSetup = inputs
        self._inputs:Mapping[str, System] = None
        
        self.link_outputs:VehicleSetup = outputs
        self._outputs:Mapping[str, Any] = None

    def hook(self, vehicle:Vehicle) -> None:
        if self.requirements.matches(vehicle):

            self._inputs = self.link_inputs.get_systems(vehicle)
            if self._inputs is None:
                self._inputs = {}

            self._outputs = self.link_outputs.get_systems(vehicle)
            if self._outputs is None:
                self._outputs = {}

            self.link(list(self._inputs.values()), list(self._outputs.values()))

        else:
            raise RuntimeError("Vehicle does not meet ADAS system requirements")

    def _get_output(self, name:str) -> System:
        return self._outputs.get(name, None)

    def compute(self):
        self.update(**self._inputs)   

    @abstractmethod
    def update(self, **kwargs) -> Mapping[str, Any]:
        raise NotImplementedError()

    def report(self) -> str:
        return "ADAS operational"
