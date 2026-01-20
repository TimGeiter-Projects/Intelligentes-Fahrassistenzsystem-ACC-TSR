from __future__ import annotations
from datetime import datetime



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
                
    # Hinzugefügt für ODD           
    def is_daytime(self):
        dt = datetime.fromtimestamp(self.time)
        month = dt.month
        hour = dt.hour
    
        if 4 <= month <= 9:  # Sommer
            return 5 <= hour < 21
        else:                # Winter
            return 7 <= hour < 17


)