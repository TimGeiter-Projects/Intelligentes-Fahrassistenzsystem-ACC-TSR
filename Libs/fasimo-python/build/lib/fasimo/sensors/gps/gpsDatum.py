from __future__ import annotations
from time import time as now # arggg :(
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

    def is_daytime(self):
        """
        Berücksichtigt Winter- und Sommerzeit in Deutschland.
        """
        dt = datetime.fromtimestamp(self.time)
        hour = dt.hour
        month = dt.month
        
        # Sommerzeit (Ende März bis Ende Oktober): ca. 6:00 - 21:00 Uhr
        # Winterzeit (November bis März): ca. 7:00 - 17:00 Uhr
        if 3 <= month <= 10:  # Sommerzeit
            return 6 <= hour < 21
        else:  # Winterzeit
            return 7 <= hour < 17
