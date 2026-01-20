from typing import Any, Dict
from time import time
from numpy.random import normal
from .weatherSensor import WeatherSensor
from .weatherDatum import WeatherDatum

class WeatherSensorDummy(WeatherSensor):

    def __init__(self, datum:WeatherDatum|None = None):
        super().__init__()
        self.state = WeatherDatum()
        self.default = datum if datum is not None else WeatherDatum(
            time = time(),
            temperature_c = 20.0,
            wind_speed_kmh = 6.0,
            relative_humidity= 70.0,
            snowfall=False,
            rain=False
        )

    def read(self) -> WeatherDatum:
        return WeatherDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        if isinstance(data, Dict):
            self.default.update_from_dict(data)
            return True
        return False

    def compute(self) -> None:
        
        # additive noise for sensor readings
        noise_temp = normal(loc=0, scale=0.1,  size=1)[0]
        noise_wind = normal(loc=0, scale=0.01, size=1)[0]
        noise_humd = normal(loc=0, scale=0.2,  size=1)[0]

        self.state.time = self.default.time # dont advance time automatically 
        
        self.state.temperature_c = self.default.temperature_c + float(noise_temp)
        self.state.wind_speed_kmh = self.default.wind_speed_kmh + float(noise_wind)
        self.state.relative_humidity = self.default.relative_humidity + float(noise_humd)

        # simply copy weather situation variables, should not be modified
        self.state.snowfall = self.default.snowfall
        self.state.rain = self.default.rain

