from typing import Set
from threading import Thread, Event
from time import perf_counter, sleep
from sys import exc_info
from traceback import format_exception
from typing import Optional, Callable
from fasimo.platform import PlatformCapability

SimstepCallback = Callable[[], None]

class VehicleSimulation(PlatformCapability):

    def __init__(self, vehicle: "Vehicle"):
        super().__init__()
        self.vehicle = vehicle
        self.platform = None
        self.thread: Optional[Thread] = None
        self._stop_event = Event()
        self._pause_event = Event()
        self._mode = "freerun"  # "freerun" or "fixed_rate"
        self._target_fps: Optional[float] = None
        self._last_step_duration: float = 0.0
        self.hooks_pre:SimstepCallback = set()
        self.hooks_post:SimstepCallback = set()
        self.pause()

    def get_name(self) -> str:
        return "VehicleSimulation"

    def initialize(self, platform: "Platform") -> None:
        self.platform = platform
        # self.vehicle.initialize(self.platform)

        if self.thread is None and self.vehicle is not None:
            self._stop_event.clear()
            self.thread = Thread(target=self._run_loop, daemon=True)
            self.thread.start()

    def shutdown(self, platform: "Platform") -> None:
        if self.thread is not None:
            self._stop_event.set()
            self._pause_event.clear()
            self.thread.join()
            self.thread = None

    def _run_loop(self) -> None:
        while not self._stop_event.is_set():
            if self._pause_event.is_set():
                sleep(0.001)
                continue
            
            try:
                start = perf_counter()
                for hook in self.hooks_pre:
                    hook()
                self.vehicle.step_simulation()
                for hook in self.hooks_post:
                    hook()
                end = perf_counter()
                self._last_step_duration = end - start
            except Exception:
                exc_type, exc_value, exc_tb = exc_info()
                tb_str = "".join(format_exception(exc_type, exc_value, exc_tb))
                print("Exception in Simulation Thread - Continuing")
                print(tb_str)

            if self._mode == "fixed_rate" and self._target_fps is not None and self._target_fps > 0:
                frame_time = 1.0 / self._target_fps
                remaining = frame_time - self._last_step_duration
                if remaining > 0:
                    sleep(remaining)

    def set_freerun(self) -> None:
        self._mode = "freerun"
        self._target_fps = None

    def set_fixed_rate(self, fps: float) -> None:
        if fps <= 0:
            self.set_freerun()
        else:
            self._mode = "fixed_rate"
            self._target_fps = fps

    def get_step_duration(self) -> float:
        return self._last_step_duration

    def pause(self) -> None:
        self._pause_event.set()

    def resume(self) -> None:
        self._pause_event.clear()

    def is_paused(self) -> bool:
        return self._pause_event.is_set()

    def is_running(self) -> bool:
        return self.thread is not None and self.thread.is_alive() and not self._stop_event.is_set()

    def add_simstep_hook(self, callable:SimstepCallback, pre:bool=False, post:bool=False) -> None:
        if pre:
            self.hooks_pre.add(callable)
        if post:
            self.hooks_post.add(callable)

    def remove_simstep_hook(self, callable:SimstepCallback) -> None:
        self.hooks_pre.discard(callable)
        self.hooks_post.discard(callable)
