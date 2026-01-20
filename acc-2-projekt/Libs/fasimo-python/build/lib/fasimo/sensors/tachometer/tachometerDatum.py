from __future__ import annotations

class TachometerDatum:

    def __init__(self,
                 speed_in_kmh:float=0.0,
                 orig:TachometerDatum=None):
        if orig is not None:
            self.speed_in_kmh = orig.speed_in_kmh
        else:
            self.speed_in_kmh = speed_in_kmh

    def update_from_dict(self, data: dict):
        for key, value in data.items():
            if hasattr(self, key) and value is not None:
                setattr(self, key, value)
