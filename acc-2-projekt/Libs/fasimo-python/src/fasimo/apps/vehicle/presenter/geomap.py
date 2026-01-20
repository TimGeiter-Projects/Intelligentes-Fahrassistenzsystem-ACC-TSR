from typing import Any
from time import sleep
from asyncio import get_running_loop

from textual.app import ComposeResult
from textual.widgets import Input, Static
from textual.widgets import Static

from fasimo.apps.vehicle.presenter import Presenter
from fasimo.vehicle.sensors.geomap import GeomapDatum, GeomapStreetTypes, GeomapSensor

class GeomapPresenter(Presenter):

    TYPE = GeomapSensor
    TITLE = "GeomapSensor"

    def __init__(self, presentable: Any) -> None:
        super().__init__(presentable)
        self.oldhash = None
        self.geomap = presentable

    def compose(self) -> ComposeResult:
        yield Static("Country:")
        yield Input(placeholder="---", valid_empty=True, id="country_code")
        yield Static("Street:")
        yield Input(placeholder="---", valid_empty=True, id="street_type")
        
    def update(self) -> None:
        datum: GeomapDatum = self.geomap.read()
        if (newhash := hash(datum)) != self.oldhash:
            self.oldhash = newhash

            input_country_code = self.query_one("#country_code", Input)
            if datum.country_code == "zz":
                input_country_code.placeholder = "UNKNOWN"
            else:
                input_country_code.placeholder = str(datum.country_code)

            input_street_type = self.query_one("#street_type", Input)
            input_street_type.placeholder = datum.street_type.name

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        success = False
        
        if event.input.id == "country_code":
            value = "zz"
            if event.value:
                value = str(event.value.strip())
            update = {"country_code": value}
            success = self.geomap.write(update)
            
        if event.input.id == "street_type":
            value = str(event.value.strip())
            if value in GeomapStreetTypes.BY_NAME:
                update = {"street_type": GeomapStreetTypes.BY_NAME[value]}
                success = self.geomap.write(update)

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
    