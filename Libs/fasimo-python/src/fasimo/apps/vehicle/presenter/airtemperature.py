from typing import Any
from time import sleep
from asyncio import get_running_loop

from textual.app import ComposeResult
from textual.widgets import Input, Static
from textual.widgets import Static

from fasimo.apps.vehicle.presenter import Presenter
from fasimo.vehicle.sensors.airtemperature import AirTemperatureDatum, AirTemperatureSensor

class AirtemperaturePresenter(Presenter):

    TYPE = AirTemperatureSensor
    TITLE = "AirtemperatureSensor"

    def __init__(self, presentable: Any) -> None:
        super().__init__(presentable)
        self.oldhash = None
        self.airsensor = presentable

    def compose(self) -> ComposeResult:
        yield Static("Air Temperature:")
        yield Input(placeholder="---°C", valid_empty=True, type="number", id="air_temperature_in_degC")

    def update(self) -> None:
        datum: AirTemperatureDatum = self.airsensor.read()
        if (newhash := hash(datum)) != self.oldhash:
            self.oldhash = newhash

            input_temp = self.query_one("#air_temperature_in_degC", Input)
            if datum.air_temperature_in_degC is None:
                input_temp.placeholder = "---°C"
            else:
                input_temp.placeholder = f"{datum.air_temperature_in_degC :.3f}°C"

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id in ["air_temperature_in_degC"]:

            # update odometer sensor (if write is accepted, see dummy)
            value = float(event.value.strip()) if event.value else 0.0
            update = {event.input.id: value}
            success = self.airsensor.write(update)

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
        