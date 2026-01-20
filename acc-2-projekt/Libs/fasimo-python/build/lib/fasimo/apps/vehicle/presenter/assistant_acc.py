from typing import Any
from textual.app import ComposeResult
from textual.widgets import Input, Switch
from textual.containers import HorizontalGroup

from fasimo.apps.vehicle.presenter import Presenter
from fasimo.vehicle.assistants.acc import ACCAssistant

from time import sleep
from asyncio import get_running_loop

class ACCAssistantPresenter(Presenter):

    TYPE = ACCAssistant
    TITLE = "ACCAssistant"

    def __init__(self, presentable: Any) -> None:
        super().__init__(presentable)
        self.oldhash = None
        self.accassistant = presentable

    def compose(self) -> ComposeResult:
        yield HorizontalGroup(
            Switch(value=self.accassistant.is_active(), id="switch_active"),
            Input(placeholder="---kmh", valid_empty=True, type="number", id="set_speed")
        )

    def update(self) -> None:
        newhash = hash((
            active := self.accassistant.is_active(),
            speed  := self.accassistant.get_target_speed()
        ))
        if newhash != self.oldhash:
            self.oldhash = newhash

            switch_active = self.query_one("#switch_active", Switch)
            input_speed = self.query_one("#set_speed", Input)

            if not active:
                switch_active.value = False
                input_speed.placeholder = "ACC-OFF"
            else:
                switch_active.value = True
                display_speed = "NOT-SET" if speed is None else f"{speed :.1f}kmh"
                input_speed.placeholder = display_speed
    
    async def on_switch_changed(self, event: Switch.Changed) -> None:
        if event.switch.id == "switch_active":
            self.accassistant.set_active(event.value)

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id == "set_speed":

            # update set speed
            value = float(event.value.strip()) if event.value else None
            self.accassistant.set_target_speed(value)
            event.input.value = ""

            # flash green
            event.input.styles.background = "green"
            def resetstyle():
                sleep(0.3)
                event.input.styles.background = "transparent"
            get_running_loop().run_in_executor(None, resetstyle)
