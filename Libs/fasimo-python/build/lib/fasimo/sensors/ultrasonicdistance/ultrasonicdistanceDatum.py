from __future__ import annotations

class UltrasonicDistanceDatum:
    """Stored ultrasonic sensor distance readings"""

    def __init__(self, 
                 distance_in_m:float=0.0,
                 orig:UltrasonicDistanceDatum = None):
        if orig is not None:
            self.distance_in_m = orig.distance_in_m
        else:
            self.distance_in_m = distance_in_m

    def update_from_dict(self, data: dict):
        for key, value in data.items():
            if hasattr(self, key) and value is not None:
                setattr(self, key, value)
