from random import random
from numpy.typing import NDArray
from time import time
from fasimo.platform import PlatformCapability
from fasimo.platform.caps.fasimo import VehicleSimulation
from fasimo.video import VideoImageSource

class VideosimCapability(PlatformCapability):

    def __init__(self, path:str, default_speed:float=50.0):
        super().__init__([VehicleSimulation])
        self.path:str = path
        self.video:VideoImageSource = VideoImageSource(path, False, True, on_reset=self._on_reset)
        self.default_speed:float = default_speed
        self.last_time = None
        self.current_frame:NDArray|None = None
        self.current_framenr:int = -1
        self.current_speed:float = self.default_speed # kmh
        self.current_distance:float = 0.0 # meter
        self._on_reset()

    def _on_reset(self) -> None:
        self.last_time = None
        self.current_frame = None
        self.current_framenr = 0
        # self.current_speed = self.default_speed
        self.current_distance = 0.0
        
    def _step(self) -> None:
        
        dT = time() - self.last_time if self.last_time is not None else 0.0
        self.last_time = time()
        
        # read next frame, respecting 'time warp'
        speed_ratio = self.current_speed / self.default_speed if self.default_speed > 0 else 1.0

        old_frames:int = self.video.get_frame_counter()
        if speed_ratio > 1.0:
            # faster than default: occasionally skip a frame to move quicker
            self.current_frame = self.video.read()
            if self.current_frame is not None:
                extra_prob = speed_ratio - 1.0  # probability to skip an extra frame
                if random() < extra_prob:
                    _ = self.video.read()  # skip one additional frame
        elif speed_ratio < 1.0:
            # slower than default: occasionally skip reading to slow down
            skip_prob = 1.0 - speed_ratio  # probability to omit reading this frame
            if random() < skip_prob:
                self.current_frame = None
            else:
                self.current_frame = self.video.read()
        else:
            self.current_frame = self.video.read()
        dFrames:int = self.video.get_frame_counter() - old_frames
        if dFrames < 0:
            dFrames = 1
        
        self.current_framenr = self.video.get_frame_counter()
        self.current_distance += dT * dFrames * (self.current_speed / 3.6)
        
    def get_name(self) -> str:
        return "VideoSimulation"

    def initialize(self, platform:"Platform") -> None:
        self.video.open()
        
        sim = platform.get_capability(VehicleSimulation)
        if sim is not None:
            sim.add_simstep_hook(self._step, pre=True)
        
    def shutdown(self, platform:"Platform") -> None:
        self.video.close()

        sim = platform.get_capability(VehicleSimulation)
        if sim is not None:
            sim.remove_simstep_hook(self._step)
