from __future__ import annotations
from typing import Optional

class PrecipitationDatum:

    def __init__(self, 
                 precipitation_in_mmh:float=0.0,
                 orig:Optional[PrecipitationDatum] = None):
        if orig is not None:
            self.precipitation_in_mmh = orig.precipitation_in_mmh
        else:
            self.precipitation_in_mmh = precipitation_in_mmh

    def update_from_dict(self, data: dict):
        for key, value in data.items():
            if hasattr(self, key) and value is not None:
                setattr(self, key, value)
