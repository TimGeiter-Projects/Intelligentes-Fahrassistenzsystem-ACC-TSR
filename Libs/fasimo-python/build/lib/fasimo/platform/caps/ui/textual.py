from fasimo.platform import PlatformCapability

class TextualApp(PlatformCapability):

    def __init__(self, app):
        super().__init__()
        self.app = app

    def get_name(self) -> str:
        return "TextualApp"

    def initialize(self, platform:"Platform") -> None:
        # import only when necessary
        # nothing to do, just test import
        from textual.app import App
        
    def shutdown(self, platform:"Platform") -> None:
        pass
