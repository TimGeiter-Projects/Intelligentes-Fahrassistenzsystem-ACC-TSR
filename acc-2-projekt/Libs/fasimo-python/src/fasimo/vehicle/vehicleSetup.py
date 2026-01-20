from __future__ import annotations
from typing import Mapping
from .system import System
from .vehicle import Vehicle

SetupDict = Mapping[str, type]

class VehicleSetup:

    def __init__(self, setup: SetupDict = None):
        self.setup = {} if setup is None else setup

    def join(self, other: VehicleSetup) -> None:
        self.setup.update(other.setup)

    def matches(self, vehicle: Vehicle) -> bool:
        return all(
            (system := vehicle.get_system(name)) is not None and\
            isinstance(system, etype)
            for name, etype in self.setup.items()
        )
    
    def get_missing(self, vehicle:Vehicle) -> SetupDict:
        return {
            name: etype
            for name, etype in self.setup.items()
            if not isinstance(vehicle.get_system(name), etype) 
        }
    
    def get_systems(self, vehicle: Vehicle) -> Mapping[str, System]:
        return {
            name: vehicle.get_system(name)
            for name in self.setup.keys()
        }
