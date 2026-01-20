from typing import Dict
from ..platform.caps import PlatformCapability
from ..platform.caps.fasimo import VehicleSimulation
from .silabConnection import SilabConnection, msg_type

class SilabCapability(PlatformCapability):

    def __init__(self,
                 host:str="localhost",
                 port:int=9000):
        super().__init__([VehicleSimulation])
        self.connection = SilabConnection(host=host, port=port)

    def get_name(self) -> str:
        return "SilabCapability"

    def get_connection(self) -> SilabConnection:
        return self.connection

    def add_send(self, name:str, value: msg_type) -> None:
        self.connection.add_send_value(name, value)

    def last_received(self) -> Dict[str, msg_type]:
        return self.connection.get_last_received()

    def _on_simstep_finish(self) -> None:
        if self.connection:
            self.connection.send()
            self.connection.receive()

    def initialize(self, platform:"Platform") -> None:
        if self.connection is not None:
            self.connection.connect()
    
        sim = platform.get_capability(VehicleSimulation)
        if sim is not None:
            sim.add_simstep_hook(self._on_simstep_finish, post=True)
        
    def shutdown(self, platform:"Platform") -> None:
        if self.connection is not None:
            self.connection.disconnect()

        sim = platform.get_capability(VehicleSimulation)
        if sim is not None:
            sim.remove_simstep_hook(self._on_simstep_finish)
