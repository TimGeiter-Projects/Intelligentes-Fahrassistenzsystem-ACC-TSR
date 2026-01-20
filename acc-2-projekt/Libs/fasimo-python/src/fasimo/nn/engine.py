from typing import Generic, TypeVar, Optional, Type, List
from abc import ABC, abstractmethod
from fasimo.vehicle import System
from fasimo.nn import NNModel, NNLibCapability

TM = TypeVar("TM", bound=NNModel)
TX = TypeVar("TX")
TY = TypeVar("TY")

EngineRequirements = Optional[List[Type[NNLibCapability]]] 

class InferenceEngine(Generic[TM, TX, TY], System, ABC):
    
    def __init__(self, requirements:EngineRequirements=None) -> None:
        super().__init__(requirements)
        self.model:Optional[TM] = None
    
    @abstractmethod
    def _load_model(self, path:str) -> TM:
        pass
    
    def load(self, path:str) -> None:
        self.model = self._load_model(path)
    
    @abstractmethod
    def predict(self, x:TX, **kwargs) -> TY:
        pass

    def compute(self):
        pass
