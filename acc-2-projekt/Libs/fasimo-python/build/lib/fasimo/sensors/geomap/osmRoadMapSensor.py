from typing import Any, Optional
from json import loads
from time import time
from urllib.parse import quote
from collections import Counter

from ...platform.caps.network import WebRequests
from .geomapDatum import GeomapDatum, GeomapStreetType
from .geomapSensor import GeomapSensor

class OSMRoadMapSensor(GeomapSensor):

    COOLDOWN = 5 # 5 second rate limit for api

    def __init__(self, datum:GeomapDatum|None = None):
        super().__init__()
        self.webrequest = None
        self.last_request_at = time()
        self.latlon = None
        self.latlon_changed = False
        self.query_country = None
        self.query_type = None
        self.state = GeomapDatum()

    def read(self) -> GeomapDatum:
        return GeomapDatum(orig=self.state)

    def write(self, data:Any) -> bool:
        return False

    def hook(self, vehicle: "Vehicle") -> None:
        self.webrequest = vehicle.platform.get_capability(WebRequests)

    def set_location(self, lat: float = 0.0, lon: float = 0.0) -> None:
        self.latlon = (lat, lon)
        self.latlon_changed = True

    def _update_info_nominatim(self) -> None:
        
        # request nominatim web service
        lat, lon = self.latlon
        url = f"https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat={str(lat)}&lon={str(lon)}"
        response = self.webrequest.request_page(url)
        data = loads(response) if response else {}

        # parse country code
        country_code = ""
        address = data.get("address", {})
        country_code = address.get("country_code", "") or ""
        self.query_country = country_code
        
    def _update_info_overpass(self) -> None:
        
        # request overpass-api web service
        lat, lon = self.latlon
        query = f"[out:json];way(around:8,{str(lat)},{str(lon)})[\"highway\"];out tags;"
        url = "https://overpass-api.de/api/interpreter?data=" + quote(query)
        response = self.webrequest.request_page(url)
        data = loads(response) if response else {}
        
        def classify_road(way):
            tags = way.get("tags", {})
            highway = tags.get("highway", "").lower()

            # --- Determine road category ---
            if highway in ("residential",):
                road_type = GeomapStreetType.RESIDENTIAL
            elif highway in ("living_street", "service", "unclassified"):
                road_type = GeomapStreetType.CITY
            elif highway in ("motorway", "trunk", "primary", "secondary"):
                road_type = GeomapStreetType.HIGHWAY
            elif highway in ("tertiary", "track", "path"):
                road_type = GeomapStreetType.RURAL
            else:
                road_type = GeomapStreetType.UNKNOWN

            return road_type
        
        # majority vote over road type
        road_types = [classify_road(element) for element in data["elements"]]
        if road_types:
            majority_road_type = Counter(road_types).most_common(1)[0][0]
        else:
            majority_road_type = GeomapStreetType.UNKNOWN

        self.query_type = majority_road_type

    def compute(self) -> None:
        
        # if position did not change, dont update
        if not self.latlon_changed:
            return
        self.latlon_changed = False
        
        # request cooldown (rate limit, respect nominatim rules)
        if  self.last_request_at is not None and\
            self.latlon is not None and\
            time() - self.last_request_at < self.COOLDOWN:
            self._update_info_nominatim()
            self._update_info_overpass()
            self.state = GeomapDatum(self.query_country, self.query_type)
        self.last_request_at = time()
        