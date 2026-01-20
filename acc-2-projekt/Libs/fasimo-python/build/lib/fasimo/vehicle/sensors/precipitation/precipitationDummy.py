from fasimo.vehicle.sensors.precipitation import PrecipitationDatum, PrecipitationSensor

class PrecipitationDummy(PrecipitationSensor):

    def __init__(self, datum:PrecipitationDatum):
        super().__init__()
        self.default = datum

    def read(self) -> PrecipitationDatum:
        return self.default

    def report(self) -> str:
        return "PrecipitationDummy Sensor"

    def compute(self) -> None:
        pass
