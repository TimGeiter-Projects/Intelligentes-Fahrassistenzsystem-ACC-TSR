from __future__ import annotations

class ClockDatum:
    """Stored clock time data"""

    def __init__(self, 
                 seconds_after_epoch:float=0.0,
                 orig:ClockDatum = None):
        if orig is not None:
            self.seconds_after_epoch = orig.seconds_after_epoch
        else:
            self.seconds_after_epoch = seconds_after_epoch

    def update_from_dict(self, data: dict):
        for key, value in data.items():
            if hasattr(self, key) and value is not None:
                setattr(self, key, value)
