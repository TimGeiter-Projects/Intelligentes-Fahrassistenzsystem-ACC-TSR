from typing import Type, List

class PlatformCapability:

    def __init__(self, requirements:List[Type]=None):
        self.requirements:List[Type] = requirements if requirements is not None else []

    def get_name(self) -> str:
        return "PlatformCapabilityBase"

    def initialize(self, platform:"Platform") -> None:
        pass
    
    def tick(self) -> None:
        pass
    
    def shutdown(self, platform:"Platform") -> None:
        pass
