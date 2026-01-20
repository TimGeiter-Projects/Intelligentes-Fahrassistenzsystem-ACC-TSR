from __future__ import annotations

class GPSDatum:
    "Stores GPS Data"

    def __init__(self, 
                 time:      float=0.0, 
                 elevation: float=0.0,
                 longitude: float=0.0,
                 latitude:  float=0.0,
                 orig:GPSDatum = None):
        if orig is not None:
            self.time      = orig.time
            self.elevation = orig.elevation
            self.longitude = orig.longitude
            self.latitude  = orig.latitude   
        else:
            self.time:float = time
            self.elevation:float = elevation
            self.longitude:float = longitude
            self.latitude:float = latitude

    def update_from_dict(self, data: dict):
        for key, value in data.items():
            if hasattr(self, key) and value is not None:
                setattr(self, key, value)
