from typing import Any

from textual.app import ComposeResult
from textual.widgets import Static

from fasimo.apps.vehicle.presenter import Presenter
from fasimo.vehicle.components.indicator import IndicatorLight

class IndicatorPresenter(Presenter):

    TYPE = IndicatorLight
    TITLE = "IndicatorLight"

    def __init__(self, presentable: Any) -> None:
        super().__init__(presentable)
        self.oldhash = None
        self.indicator = presentable

    def compose(self) -> ComposeResult:
        yield Static("State:", id="state_display")

    def update(self) -> None:
        datum: bool = self.indicator.is_turned_on()
        if (newhash := hash(datum)) != self.oldhash:
            self.oldhash = newhash

            state_display = self.query_one("#state_display", Static)
            if self.indicator.is_turned_on():
                state_display.content = "State:  ON"
            else:
                state_display.content = "State: OFF"
