from .presenter import Presenter

from .gps import GPSPresenter
from .odometer import OdometerPresenter
from .tachometer import TachometerPresenter
from .airtemperature import AirtemperaturePresenter
from .onboardclock import OnboardClockPresenter
from .geomap import GeomapPresenter
from .precipitation import PrecipitationPresenter
from .distance import LidarDistancePresenter, RadarDistancePresenter, UltrasonicsDistancePresenter

from .assistant_acc import ACCAssistantPresenter

from .indicator import IndicatorPresenter

AVAILABLE_PRESENTER = [
    GPSPresenter,
    OdometerPresenter,
    TachometerPresenter,
    AirtemperaturePresenter,
    OnboardClockPresenter,
    GeomapPresenter,
    PrecipitationPresenter,
    LidarDistancePresenter,
    RadarDistancePresenter,
    UltrasonicsDistancePresenter,
    
    ACCAssistantPresenter,

    IndicatorPresenter
]
