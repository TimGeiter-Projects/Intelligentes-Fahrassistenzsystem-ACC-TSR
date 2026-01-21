from typing import Any
from time import sleep
from asyncio import get_running_loop

from textual.app import ComposeResult
from textual.widgets import Input, Static
from textual.widgets import Static
from textual.containers import HorizontalGroup

from fasimo.apps.vehicle.presenter import Presenter
from fasimo.vehicle.sensors.precipitation import PrecipitationDatum, PrecipitationSensor, PrecipitationValues

class PrecipitationPresenter(Presenter):

    TYPE = PrecipitationSensor
    TITLE = "PrecipitationSensor"

    def __init__(self, presentable: Any) -> None:
        super().__init__(presentable)
        self.oldhash = None
        self.precipitation = presentable

    def compose(self) -> ComposeResult:
        yield Static("---", id="classification")
        yield Input(placeholder="---mm/h", valid_empty=True, id="precipitation_in_mmh")

    def update(self) -> None:
        datum: PrecipitationDatum = self.precipitation.read()
        if (newhash := hash(datum)) != self.oldhash:
            self.oldhash = newhash

            input_precipitation = self.query_one("#precipitation_in_mmh", Input)
            input_precipitation.placeholder = f"{datum.precipitation_in_mmh:.3f}mm/h"

            input_class = self.query_one("#classification", Static)
            if PrecipitationValues.VALUES:
                precipitation = datum.precipitation_in_mmh
                items = sorted(
                    PrecipitationValues.VALUES.items(),
                    key=lambda item: item[1]
                )

                lowest_key, lowest_value = items[0]
                if precipitation < lowest_value:
                    classification = "kein niederschlag"
                else:
                    classification = "kein niederschlag"
                    for key, value in items:
                        if precipitation >= value:
                            classification = key
                        else:
                            break
            else:
                classification = "kein niederschlag"

            input_class.content = classification


    async def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id in ["precipitation_in_mmh"]:

            # update precipitation sensor (if write is accepted, see dummy)
            value = float(event.value.strip()) if event.value else 0.0
            update = {event.input.id: value}
            success = self.precipitation.write(update)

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
        