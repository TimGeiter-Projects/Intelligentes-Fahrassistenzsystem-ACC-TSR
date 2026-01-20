from fasimo.vehicle.components.indicator import IndicatorLight

class IndicatorLightDummy(IndicatorLight):
    
    def __init__(self, name:str, abrv:str):
        super().__init__()
        self.current = False
        self.name = name
        self.abrv = abrv

    def is_turned_on(self) -> bool:
        return self.current
    
    def turn_on(self) -> None:
        self.current = True
    
    def turn_off(self) -> None:
        self.current = False

    def get_name(self) -> str:
        return self.name
    
    def get_abrv(self) -> str:
        return self.abrv

    def report(self):
        return f"StatusIndicatorLightDummy {self.name}({self.abrv}) current state: {self.current}"
