from __future__ import annotations
from typing import Callable
from fasimo.vehicle import System

class ODDRule:

    def __init__(self, name:str, system:System, condition:Callable[[System], bool]):
        self._name = name
        self._system = system
        self._condition = condition

    def is_satisfied(self) -> bool:
        return self._condition(self._system)
    
    def get_name(self) -> str:
        return self._name

RULE_TRUE  = ODDRule("true",  None, condition=lambda sys: True)
RULE_FALSE = ODDRule("false", None, condition=lambda sys: False) 
