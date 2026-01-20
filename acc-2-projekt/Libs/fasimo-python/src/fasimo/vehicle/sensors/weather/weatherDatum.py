from __future__ import annotations

class WeatherDatum:
    """Stored weather sensor information, possibly forecast"""

    def __init__(self, 
                 time:float=0.0,
                 temperature_c:float=0.0,
                 wind_speed_kmh:float=0.0,
                 relative_humidity:float=0.0,
                 snowfall:bool=False,
                 rain:bool=False,
                 orig:WeatherDatum = None):
        if orig is not None:
            self.time = orig.time
            self.temperature_c = orig.temperature_c
            self.wind_speed_kmh = orig.wind_speed_kmh
            self.relative_humidity = orig.relative_humidity
            self.snowfall = orig.snowfall
            self.rain = rain
        else:
            self.time = time
            self.temperature_c = temperature_c
            self.wind_speed_kmh = wind_speed_kmh
            self.relative_humidity = relative_humidity
            self.snowfall = snowfall
            self.rain = rain

    def update_from_dict(self, data: dict):
        for key, value in data.items():
            if hasattr(self, key) and value is not None:
                setattr(self, key, value)

    def __str__(self) -> str:
        return (f"WeatherDatum(time={self.time}, "
                f"temperature_c={self.temperature_c}, "
                f"wind_speed_kmh={self.wind_speed_kmh}, "
                f"relative_humidity={self.relative_humidity}, "
                f"snowfall={self.snowfall}, "
                f"rain={self.rain})")