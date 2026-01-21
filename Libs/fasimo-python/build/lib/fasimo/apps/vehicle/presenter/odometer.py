from typing import Any
from time import sleep
from asyncio import get_running_loop

from textual.app import ComposeResult
from textual.widgets import Input, Static
from textual.widgets import Static

from fasimo.apps.vehicle.presenter import Presenter
from fasimo.vehicle.sensors.odometer import OdometerDatum, OdometerSensor

class OdometerPresenter(Presenter):

    TYPE = OdometerSensor
    TITLE = "OdometerSensor"

    def __init__(self, presentable: Any) -> None:
        super().__init__(presentable)
        self.oldhash = None
        self.odometer = presentable

    def compose(self) -> ComposeResult:
        yield Static("Distance:")
        yield Input(placeholder="---m", valid_empty=True, type="number", id="distance_in_m")

    def update(self) -> None:
        datum: OdometerDatum = self.odometer.read()
        if (newhash := hash(datum)) != self.oldhash:
            self.oldhash = newhash

            input_distance = self.query_one("#distance_in_m", Input)
            input_distance.placeholder = f"{datum.distance_in_m :.3f}m"

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id in ["distance_in_m"]:

            # update odometer sensor (if write is accepted, see dummy)
            value = float(event.value.strip()) if event.value else 0.0
            update = {event.input.id: value}
            success = self.odometer.write(update)

            if success:
                self.update()
                event.input.value = ""
                event.input.styles.background = "green"
            else:
                event.input.styles.background = "red"

            def resetstyle():
                sleep(0.3)
                event.input.styles.background = "transparent"
            get_running_loop().run_in_executor(None, resetstyle)
        