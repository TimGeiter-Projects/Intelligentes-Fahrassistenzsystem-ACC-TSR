from fasimo.vehicle.components.hazardlight import HazardLights

class HazardLightsDummy(HazardLights):
    
    def __init__(self):
        self.current = False

    def is_turned_on(self) -> bool:
        return self.current
    
    def turn_on(self) -> None:
        self.current = True
    
    def turn_off(self) -> None:
        self.current = False
    
    def report(self):
        return f"HazardLightsDummy current state: {self.current}"
