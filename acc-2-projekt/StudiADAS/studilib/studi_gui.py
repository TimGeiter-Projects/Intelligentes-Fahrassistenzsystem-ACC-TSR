from typing import Any

from textual.app import ComposeResult
from textual.widgets import Input, Static
from textual.widgets import Static

from fasimo.apps.vehicle.presenter import Presenter

# *************************************************************************************************
# * FaSiMo Python erlaubt es GUI-Elemente zu erzeugen um mit Systemen zu interagieren. Diese      *
# * Elemente werden mit Hilfe von Textual (https://textual.textualize.io/) erzeugt und werden,    *
# * im Kontext der Bibliothek Presenter genannt. Presenter leiten von                             *
# * textual.containers.VerticalGroup ab. Für viele Systeme (z.B. Sensoren, Assistenten,           *
# * Komponenten) werden bereits Elemente bereitgestellt.                                          *
# * Sie können den Presenter unten für ihre Zwecke anpassen.                                      *
# *************************************************************************************************

class StudiADASPresenter(Presenter):

    TYPE = "StudiADAS"      # Typ des darzustellenden Systems (wird in studi_setup ausgetauscht)
    TITLE = "StudiADAS"     # Name des Presenters

    # CSS Code zum stylen der Elemente
    CSS = """ \    
    * {
        background-color: purple
    }
    """

    def __init__(self, presentable: Any) -> None:
        super().__init__(presentable)
        self.adas = presentable

    def compose(self) -> ComposeResult:
        yield Static("Debug Values:")
        yield Static("adas.debug = ---", id="debug_out")
        yield Input(placeholder="---", valid_empty=True, type="text", id="debug_in")

    # wird jede Frame ausgeführt
    def update(self) -> None:
        input_debug = self.query_one("#debug_out", Static)
        input_debug.content = f"adas.debug = {str(self.adas.debug)}"

    # Wird ausgeführt, wenn eine Eingabe passiert
    async def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id in ["debug_in"]:

            # update gps sensor (if write is accepted, see dummy)
            value = str(event.value.strip()) if event.value else 0.0
            self.adas.debug = value
