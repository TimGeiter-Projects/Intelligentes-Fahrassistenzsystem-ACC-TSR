from typing import Generator
from time import sleep

from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual.widgets import Static, Collapsible, TabbedContent, TabPane, Footer
from textual import work

from fasimo.vehicle import Vehicle
from fasimo.apps.vehicle.presenter import AVAILABLE_PRESENTER

class VehicleControlApp(App):
    CSS = """
    """

    def __init__(self, vehicle:Vehicle) -> None:
        super().__init__()
        self.vehicle = vehicle
        self.presenters = []

    def _system_presenter_pairs(self) -> Generator:
        for name, system in self.vehicle.systems.items():
            for presenter_class in AVAILABLE_PRESENTER:
                if isinstance(system, presenter_class.TYPE):
                    yield (name, system, presenter_class)

    def compose_dashboard(self) -> Vertical:
        return Vertical(Static("Dashboard not implemented yet"))

    def compose(self) -> ComposeResult:
        yield Footer()

        if self.vehicle is not None:
            with TabbedContent(initial="components"):

                with TabPane("Components", id="components"):
                    for name, sys, clazz in self._system_presenter_pairs():
                        with Collapsible(
                            title=f"{clazz.TITLE} - '{name}'",
                            id=f"presenter_{name}",
                            collapsed=False):
                            presenter = clazz(sys)
                            self.presenters.append(presenter)
                            yield presenter

                    if not self.presenters:
                        yield Static("No systems present in vehicle")
            
                with TabPane("Dashboard", id="dashboard"):
                    yield self.compose_dashboard()
        
        else:              
            yield Static("No Vehicle set", id="status")
        
        return super().compose()

    def on_mount(self) -> None:
        # Start background loop
        self.run_update_loop()

    @work(thread=True)
    def run_update_loop(self) -> None:
        """Runs a blocking update repeatedly in the background thread."""
        while True:
            self.call_from_thread(self.update_status)
            sleep(0.1)

    def update_status(self) -> None:
        for presenter in self.presenters:
            presenter.update()