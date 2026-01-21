from typing import Any, Mapping
from ...adas import ODD
from .tractionControlSystemAssistant import TCSAssistant

class TCSAssistantDummy(TCSAssistant):

    def __init__(self, odd:ODD):
        super().__init__(odd)
        self._active = False

    def is_active(self) -> bool:
        return self._active 
    
    def set_active(self, active: bool) -> None:
        self._active = active

    def update(self, **kwargs) -> Mapping[str, Any]:
        return {}
