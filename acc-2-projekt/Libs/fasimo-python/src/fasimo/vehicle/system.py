from __future__ import annotations
from typing import List, Mapping, Optional, Type
from abc import ABC, abstractmethod
from fasimo.platform import PlatformCapability

SystemPlatformSpec = List[Type[PlatformCapability]]

class System(ABC):

    def __init__(self, requirements:Optional[SystemPlatformSpec]=None):
        self.link_in: List[System] = []
        self.link_out: List[System] = []
        self.platformspec: SystemPlatformSpec = requirements if requirements is not None else []

    def hook(self, vehicle:"Vehicle") -> None:
        # NOTE: avoid circular import by using string annotation for type hint
        pass

    def release(self):
        pass

    def link(self, inputs:List[System], outputs:List[System]) -> System:
        # TODO: This may break when called multiple times and other systems linked before

        # unlink existing connections
        for s in self.link_in:
            s.link_out.remove(self)
        for s in self.link_out:
            s.link_in.remove(self)

        # link new connections
        for s in inputs:
            if self not in s.link_out:
                s.link_out.append(self)
        for s in outputs:
            if self not in s.link_in:
                s.link_in.append(self)

        # update own connections
        self.link_in = inputs
        self.link_out = outputs

    @abstractmethod
    def compute(self) -> None:
        raise NotImplementedError

SystemNameMap = Mapping[str, System]
