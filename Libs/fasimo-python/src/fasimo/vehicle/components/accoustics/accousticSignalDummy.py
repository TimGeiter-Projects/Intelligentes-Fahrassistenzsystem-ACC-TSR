from fasimo.vehicle.components.accoustics import AccousticSignal

class AccousticSignalDummy(AccousticSignal):

    NAME_NONE_SOUND:str = "none"
    NAME_TOR_SOUND:str = "tor_sound"
    NAME_WARNING_SOUND:str = "warning_sound"
    NAME_NOTIFICATION_SOUND:str = "notification_sound"

    def __init__(self):
        super().__init__()
        self.current:str = self.NAME_NONE_SOUND

    def report(self) -> str:
        return f"AccousticSignalDummy playing sound: {self.current}"
    
    def play_tor_sound(self) -> None:
        self.current = self.NAME_TOR_SOUND

    def play_warning_sound(self) -> None:
        self.current = self.NAME_WARNING_SOUND

    def play_notification_sound(self) -> None:
        self.current = self.NAME_NOTIFICATION_SOUND
