from __future__ import annotations
from typing import Optional

class GeomapStreetType:
    RESIDENTIAL = GeomapStreetType("residential")
    CITY        = GeomapStreetType("city")
    HIGHWAY     = GeomapStreetType("highway")
    RURAL       = GeomapStreetType("rural")
    UNKNOWN     = GeomapStreetType("unknown")
    
    def __init__(self, name:str) -> None:
        self.name = name

class GeomapDatum:

    def __init__(self,
                 country_code:str="zz",
                 street_type:GeomapStreetType=GeomapStreetType.UNKNOWN,
                 orig:Optional[GeomapDatum]=None):
        if orig is not None:
            self.country_code = orig.country_code
            self.street_type = orig.street_type
        else:
            self.country_code: str = country_code
            self.street_type: GeomapStreetType = street_type

    def update_from_dict(self, data: dict):
        for key, value in data.items():
            if hasattr(self, key) and value is not None:
                setattr(self, key, value)

    def __str__(self) -> str:
        return f"GeomapDatum {self.country_code} {self.street_type.name}"
