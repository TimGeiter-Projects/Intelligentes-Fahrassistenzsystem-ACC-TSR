from threading import Thread
from fasimo.platform import PlatformCapability

class PyTermGUI(PlatformCapability):

    def __init__(self):
        super().__init__()
        self.manager = None
        self.thread = None

    def get_name(self) -> str:
        return "PyTermGUI"

    def initialize(self, platform:"Platform") -> None:
        # import only when necessary
        def startup():
            import pytermgui as ptg
            self.manager = ptg.WindowManager()
        self.thread = Thread(target=startup)
        self.thread.start()

    def shutdown(self, platform:"Platform") -> None:
        if self.manager is not None:
            self.manager.stop()
