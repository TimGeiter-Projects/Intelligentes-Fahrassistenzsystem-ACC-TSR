from typing import Any
from datetime import datetime

from textual.app import ComposeResult
from textual.widgets import Input, Static
from textual.widgets import Static

from fasimo.apps.vehicle.presenter import Presenter
from fasimo.vehicle.sensors.gps import GPSSensor, GPSDatum

from time import sleep
from asyncio import get_running_loop

class GPSPresenter(Presenter):

    TYPE = GPSSensor
    TITLE = "GPSSensor"

    TIMEFMT = "%H:%M:%S %Y-%m-%d"

    CSS = """ \    
    Select:focus > SelectCurrent {
        border: tall green;
    }

    Select.-expanded > SelectCurrent {
        border: tall green;
    }
    """

    def __init__(self, presentable: Any) -> None:
        super().__init__(presentable)
        self.oldhash = None
        self.gps = presentable

    def compose(self) -> ComposeResult:
        yield Static("Time:")
        yield Input(placeholder="---", valid_empty=True, type="number", id="time")
        yield Static("Elevation:")
        yield Input(placeholder="---", valid_empty=True, type="number", id="elevation")
        yield Static("Longitude:")
        yield Input(placeholder="---", valid_empty=True, type="number", id="longitude")
        yield Static("Latitude: ")
        yield Input(placeholder="---", valid_empty=True, type="number", id="latitude")

    def update(self) -> None:
        datum: GPSDatum = self.gps.read()
        if (newhash := hash(datum)) != self.oldhash:
            self.oldhash = newhash

            input_time = self.query_one("#time", Input)
            input_time.placeholder = datetime.fromtimestamp(datum.time)\
                                            .strftime(self.TIMEFMT)

            input_elevation = self.query_one("#elevation", Input)
            input_elevation.placeholder = f"{datum.elevation :.3f}m"

            input_lon = self.query_one("#longitude", Input)
            input_lon.placeholder = f"{datum.longitude:.3f}°"

            input_lat = self.query_one("#latitude", Input)
            input_lat.placeholder = f"{datum.latitude:.3f}°"

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id in ["time", "elevation", "longitude", "latitude"]:

            # update gps sensor (if write is accepted, see dummy)
            value = float(event.value.strip()) if event.value else 0.0
            update = {event.input.id: value}
            success = self.gps.write(update)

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
        