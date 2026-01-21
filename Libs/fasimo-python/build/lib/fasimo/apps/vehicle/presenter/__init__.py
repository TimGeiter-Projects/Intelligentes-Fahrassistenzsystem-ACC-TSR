from .presenter import Presenter

from .gps import GPSPresenter
from .odometer import OdometerPresenter
from .tachometer import TachometerPresenter

from .assistant_acc import ACCAssistantPresenter

from .indicator import IndicatorPresenter

AVAILABLE_PRESENTER = [
    GPSPresenter,
    OdometerPresenter,
    TachometerPresenter,

    ACCAssistantPresenter,

    IndicatorPresenter
]
