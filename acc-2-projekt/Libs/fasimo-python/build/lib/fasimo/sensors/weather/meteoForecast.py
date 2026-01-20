from typing import Any, Dict, Optional, Tuple
from time import time
from json import loads
from numpy.random import normal

from ...platform.caps.network import WebRequests
from .weatherSensor import WeatherSensor
from .weatherDatum import WeatherDatum


class MeteoForecast(WeatherSensor):

    COOLDOWN_TIME = 5 * 60  # 5 minutes
    REQUEST_URL = (
        "https://api.open-meteo.com/v1/forecast"
        "?latitude={lat}&longitude={lon}"
        "&hourly=temperature_2m,relative_humidity_2m,rain,snowfall,wind_speed_10m"
    )

    def __init__(self, hourly_time: int = 1):
        super().__init__()
        self.hourly_time = hourly_time  # time offset for the forecast
        self.state:Optional[WeatherDatum] = None

        self.lonlat: Optional[Tuple[float, float]] = None
        self.raw_data: Optional[Dict[str, Any]] = None
        self.last_request_at: Optional[float] = None
        self.webrequest: Optional[WebRequests] = None

    def hook(self, vehicle: "Vehicle") -> None:
        self.webrequest = vehicle.platform.get_capability(WebRequests)

    def read(self) -> Optional[WeatherDatum]:
        if not self.state:
            return None
        return WeatherDatum(orig=self.state)

    def write(self, data: Any) -> bool:
        return False

    def set_location(self, lon: float, lat: float) -> None:
        new_lonlat = (lon, lat)
        if self.lonlat is None:
            self.lonlat = new_lonlat
            self.last_request_at = None
            return

        # reset cooldown when location changes by much
        old_lon, old_lat = self.lonlat
        if abs(old_lon - lon) > 5.0 or abs(old_lat - lat) > 5.0:
            self.last_request_at = None

        self.lonlat = new_lonlat

    def _should_request(self) -> bool:

        # cannot request (no capability, or missing info)
        if self.webrequest is None or self.lonlat is None:
            return False

        # always request when not done already
        if self.last_request_at is None:
            return True
        
        # respect cooldown (spam protection)
        return (time() - self.last_request_at) >= self.COOLDOWN_TIME

    def compute(self) -> None:
        if not self._should_request():
            return

        # request data from open-meteo.com - be gentle please
        try:
            lon, lat = self.lonlat
            url:str = self.REQUEST_URL.format(lat=lat, lon=lon)
            response = self.webrequest.request_page(url)
            self.last_request_at = time()
            self.raw_data = loads(response)
        except Exception:
            return

        # check requested forecast time is in returned data
        time_index = self.hourly_time
        hourly = self.raw_data["hourly"]
        if self.hourly_time < 0 or time_index >= len(hourly):
            self.state = None

        # build weather datum from raw data
        self.state = WeatherDatum(
            time              = hourly["time"][time_index],
            temperature_c     = hourly["temperature_2m"][time_index],
            wind_speed_kmh    = hourly["wind_speed_10m"][time_index],
            relative_humidity = hourly["relative_humidity_2m"][time_index],
            snowfall          = hourly["snowfall"][time_index],
            rain              = hourly["rain"][time_index]
        )
