from typing import Any
from time import sleep
from asyncio import get_running_loop
from datetime import datetime

from textual.app import ComposeResult
from textual.widgets import Input, Static
from textual.widgets import Static

from fasimo.apps.vehicle.presenter import Presenter
from fasimo.vehicle.sensors.clock import OnboardClock, ClockDatum

class OnboardClockPresenter(Presenter):

    TYPE = OnboardClock
    TITLE = "OnboardClock"

    TIMEFMT = "%H:%M:%S %Y-%m-%d"

    def __init__(self, presentable: Any) -> None:
        super().__init__(presentable)
        self.oldhash = None
        self.clock = presentable

    def compose(self) -> ComposeResult:
        yield Static("Time:")
        yield Input(placeholder="---", valid_empty=True, type="number", id="time")
    
    def update(self) -> None:
        datum: ClockDatum = self.clock.read()
        if (newhash := hash(datum)) != self.oldhash:
            self.oldhash = newhash

            input_time = self.query_one("#time", Input)
            input_time.placeholder = datetime.fromtimestamp(datum.seconds_after_epoch)\
                                            .strftime(self.TIMEFMT)
                                            
    async def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id == "time":

            value = float(event.value.strip()) if event.value else 0.0
            update = {"offset": value}
            success = self.clock.write(update)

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
        