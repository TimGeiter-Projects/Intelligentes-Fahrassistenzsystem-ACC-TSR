from time import sleep, time
from textual.app import App, ComposeResult
from textual.widgets import Static
from textual import work
from textual.worker import Worker

def blocking_update():
    print("Update started…")
    sleep(1)   # Simulate slow/blocking I/O
    print("Update finished.")
    return str(time())

class TestApp(App):
    CSS = """
    Screen {
        align: center middle;
    }
    """

    def compose(self) -> ComposeResult:
        yield Static("Waiting for updates...", id="status")

    def on_mount(self) -> None:
        # Start background loop
        self.run_update_loop()

    @work(thread=True)
    def run_update_loop(self) -> None:
        """Runs a blocking update repeatedly in the background thread."""
        while True:
            result = blocking_update()   # ← blocking call
            # Update the UI (main thread)
            self.call_from_thread(self.update_status, result)

    def update_status(self, result: str) -> None:
        """Runs in the main/UI thread."""
        status = self.query_one("#status", Static)
        status.update(f"Last update: {result}")