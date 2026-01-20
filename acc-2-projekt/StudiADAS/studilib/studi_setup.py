from typing import List

from fasimo.vehicle import Vehicle, VehicleSetup, ADAS, ODD
from fasimo.vehicle.sensors.gps import GPSDummy, GPSSensor
from fasimo.vehicle.sensors.camera import CameraSensor
from fasimo.vehicle.sensors.tachometer import TachometerSensor
from fasimo.vehicle.assistants.acc import ACCAssistant
from fasimo.vehicle.components.indicator import IndicatorLightDummy, IndicatorLight
from fasimo.vehicle.sensors.geomap import GeomapSensor, GeomapDummy
from fasimo.vehicle.components.display import ImageDisplay
from fasimo.nn.engines.tfcnn import TFCNNInferenceEngine
from fasimo.nn.engines.yolov5 import YoloV5InferenceEngine
from fasimo.apps.vehicle.presenter import Presenter
from fasimo.vehicle.sensors.weather import WeatherSensorDummy, WeatherSensor

from .studi_gui import StudiADASPresenter
from .studi_adas import setup, update
from .studi_sort import Sort

from fasimo.vehicle.sensors.radardistance import RadarDistanceDummy, RadarDistanceSensor
from fasimo.vehicle.sensors.clock import OnboardClock, ClockSensor

# *************************************************************************************************
# * Diese Datei beinhaltet Funktionen zur Initialisierung der Simulation. Hier wird das Fahrzeug  *
# * und enthaltene System erstellt und verknüpft.                                                 *
# *************************************************************************************************

class StudiADAS(ADAS):
    """ADAS welches durch Studis implementiert wird.
    Leitet die durch das System erzeugten aufrufe an die Funktionen der Studis weiter.
    Konfiguriert die eingaben und ausgaben des Systems.
    """
    
    def __init__(self) -> None:
        # VehicleSetups beschreiben welche Komponenten (Sensoren, Aktuatoren, Systeme, ...) am Fahrzeug vorhaben sein müssen.
        # Dadurch lassen sich die im System-Blockdiagramm dargestellten Abhängigkeiten modellieren.
        # Ist eine Abhängigkeit nicht erfüllt (e.g. fehlt das System) wird ein Fehler ausgegeben.
        # Die zwei VehicleSetup beschreiben Eingabe sowie Ausgaben die intern getrennt geführt werden.
        # Dies passiert um die korrekte Arbeitsreihfolge der System zu bestimmen.
        super().__init__(
            VehicleSetup({
                "gps":GPSSensor,                # Es wird ein System namens 'gps' gefordert, welches vom typ GPSSensor ist
                "map": GeomapSensor,            # Es wird ein System namens 'map' gefordert, welches vom typ GeomapSensor ist 
                "camera":CameraSensor,          # ...
                "tachometer": TachometerSensor,
                "acc":ACCAssistant,
                "cnn": TFCNNInferenceEngine,    # Neuronale Netzwerke werden so auch bereitgestellt
                "yolo": YoloV5InferenceEngine,
                "dist_radar": RadarDistanceSensor,
                "clock": ClockSensor,
                "weather": WeatherSensor 
            }), VehicleSetup({
                "indicator": IndicatorLight,
                "diagnostic": ImageDisplay,
                "dashboard": ImageDisplay,
            }), ODD("studi_adas_odd"))
    
        self.debug = "Test Value" # This will be shown in the GUI
        self.sort_tracker = Sort()
        self.tracker_probabilities = {}
        self.tracker_confidences = {}
        self.tracker_frame_counts = {}
    
    def setup(self, **kwargs) -> None:
        setup(adas=self, **kwargs)

    def update(self, **kwargs) -> None:
        update(adas=self, **kwargs)

def make_vehicle() -> Vehicle:
    """Erzeugt und konfiguriert das Fahrzeug indem das StudiADAS installiert wird
    Hier müssen alle speziellen benötigten Systeme (z.B. gps, karten, ...) die benötigt werden
    dem Fahrzeug hinzugefügt werden. Standartsysteme (z.B. kamera, tachometer, ...) werden extern
    angefügt, eine Liste ist unten angehängt. Alle benötigten neuronalen netzwerke werden hier auch
    als Systeme mit anhgehangen.
    
    Liste extern angehängter Systeme:
    camera : CameraSensor - Eine nach vorne (in Fahrtrichtung) schauende Kamera
    tachomter : TachometerSensor - Gibt die tatsächliche Geschwindigkeit des Fahrzeuges zurück
    odometer : OdometerSensor - Gibt die seit Fahrtbeginn zurückgelegte Strecke zurück
    acc : ACCAssistant - Ein Assistenzsystem welches es erlaubt die Sollgeschwindigkeit des Fahrzeuges anzupassen
    
    Sonstige Systeme:
    
    Sensoren (fasimo.vehicle.sensors.)
    airtemperature.airTemperatureDummy - gibt Lust Temperatur in °C aus
    clock.onboardClock - gibt die aktuelle Uhrzeit zurück
    lidardistance.lidardistanceDummy - misst eine Länge mittels lidar
    precipitation.precipitationDummy - gibt den niederschlag in mm/h zurück
    radardistance.radardistanceDummy - misst eine Länge mittels radar
    ultrasonicdistance.ultrasonicdistanceDummy - misst eine Länge mittels ultraschall
    weather.weatherDummy - gibt eine wettervorhersage zurück (Temperatur, Schneefall, ...)
    
    Assistenten (fasimo.vehicle.assistants.)
    asr.antiSlipRegulationAssistantDummy - ASR System dummy 
    tcs.tractionControlSystemDummy - TSR System dummy
    
    Aktuatoren (fasimo.vehicle.components.)
    accoustics.accousticSignalDummy - Gibt ein akkustiches Signal aus
    hazardlight.hazardLightsDummy - Warnblinker
    indicator.indicatorLight - Dashboard signalleuchte
    """
    
    # Erzeugen des Fahrzeugs
    vehicle = Vehicle()
    
    # 'Simple' Systeme des Fahrzeugs (sollten im Blockdiagramm auftreten)
    vehicle.add_system("gps", GPSDummy())       # Erlaubt es die GPS-Position in der App einzugeben
    vehicle.add_system("map", GeomapDummy())    # Erlaubt es land und straßentyp in der App einzugeben
    vehicle.add_system("indicator", IndicatorLightDummy("indicator", "ind")) # ON/OFF Anzeige des Systemzustands
    vehicle.add_system("weather", WeatherSensorDummy())
    # from fasimo.vehicle.sensors.airtemperature import AirTemperatureDummy
    # vehicle.add_system("airtemperature", AirTemperatureDummy())

    vehicle.add_system("clock", OnboardClock())
    
    #from fasimo.vehicle.sensors.precipitation import PrecipitationDummy
    # vehicle.add_system("precipitation", PrecipitationDummy())
    
    # from fasimo.vehicle.sensors.lidardistance import LidarDistanceDummy
    # vehicle.add_system("dist_lidar", LidarDistanceDummy())
    
    
    vehicle.add_system("dist_radar", RadarDistanceDummy())
    
    # from fasimo.vehicle.sensors.ultrasonicdistance import UltrasonicDistanceDummy
    # vehicle.add_system("dist_ultra", UltrasonicDistanceDummy())
    
    # Neuronale Netzwerke die verwendet werden 
    vehicle.add_system("cnn", TFCNNInferenceEngine())   # Erlaubt es tf Modelle auszuführen
    vehicle.add_system("yolo", YoloV5InferenceEngine()) # Erlaubt es YOLOv5 Modelle auszuführen

    # Instantiieren und hinzufügen des StudiADAS
    vehicle.add_system("adas", StudiADAS())

    return vehicle

def get_presenter() -> List[Presenter]:
    """Gibt eine Liste der verwendeten GUI-Elemente zurück
    """
    StudiADASPresenter.TYPE = StudiADAS # Dependency injection
    return [StudiADASPresenter]
