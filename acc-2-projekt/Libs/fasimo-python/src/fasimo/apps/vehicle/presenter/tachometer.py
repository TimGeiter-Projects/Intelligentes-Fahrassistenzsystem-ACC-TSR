from typing import Any
from time import sleep
from asyncio import get_running_loop

from textual.app import ComposeResult
from textual.widgets import Input, Static
from textual.widgets import Static

from fasimo.apps.vehicle.presenter import Presenter
from fasimo.vehicle.sensors.tachometer import TachometerDatum, TachometerSensor

class TachometerPresenter(Presenter):

    TYPE = TachometerSensor
    TITLE = "TachometerSensor"

    def __init__(self, presentable: Any) -> None:
        super().__init__(presentable)
        self.oldhash = None
        self.odometer = presentable

    def compose(self) -> ComposeResult:
        yield Static("Speed:")
        yield Input(placeholder="---kmh", valid_empty=True, type="number", id="speed_in_kmh")

    def update(self) -> None:
        datum: TachometerDatum = self.odometer.read()
        if (newhash := hash(datum)) != self.oldhash:
            self.oldhash = newhash

            input_speed = self.query_one("#speed_in_kmh", Input)
            if datum.speed_in_kmh is None:
                input_speed.placeholder = "---kmh"
            else:
                input_speed.placeholder = f"{datum.speed_in_kmh :.3f}kmh"

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id in ["speed_in_kmh"]:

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
        