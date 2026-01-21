from fasimo.vehicle import System

class Component(System):
    
    def compute(self):
        pass

    def hook(self, vehicle:"Vehicle") -> None:
        pass

    def release(self):
        pass
