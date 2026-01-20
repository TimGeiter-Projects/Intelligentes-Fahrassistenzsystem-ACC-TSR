

from logging import Logger, basicConfig, getLogger 
from logging import DEBUG as LOGLVL_DEBUG 
import argparse 


LOGFILE_PATH = "simulation-log.txt"

# Parse command line arguments
def parse_args():
    """
    Accepted arguments:
    --mode           : Application mode, one of ["dummy", "videosim", "silab", "fasimo"] (default: "videosim")
    --run-app        : If set, run a textual application that exposes various functions (default: True)
    --host           : Set the hostname of the local server

    --video          : Path to video file used in videosim mode (default: "Videos/demo_0.mkv")
    
    --flask-port     : Port to expose a flask server at (default:5000)
    --run-mjpeg-test : Runs a mjpeg test stream named FlaskMJPEGTest (default:False)
    
    --silab-host     : hostname of the silab server (running the dpu)(default:localhost)
    --silab-port     : port of the silab server (default:9000)
    --export-dpu     : If set, export the DPU file (default: False)
    
    """

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mode",
        dest="mode",
        choices=["videosim", "silab", "fasimo"],
        default="videosim",
        help="Application mode",
    )
    parser.add_argument(
        "--video",
        dest="video",
        default="Videos/demo_1.mkv",
        help="Path to video file (used in videosim mode)",
    )
    parser.add_argument(
        "--silab-host",
        dest="silab_host",
        default="localhost",
        help="name of the host to connect to",
    )
    parser.add_argument(
        "--silab-port",
        dest="silab_port",
        default=9000,
        help="port of the host to connect to",
    )
    parser.add_argument(
        "--host",
        dest="host",
        default="localhost",
        help="hostname of the local host",
    )
    parser.add_argument(
        "--flask-port",
        dest="flask_port",
        default=5000,
        help="port to expose the flask server on",
    )
    parser.add_argument(
        "--run-app",
        dest="run_app",
        default=True,
        action=argparse.BooleanOptionalAction,
        help="Run the application loop",
    )
    parser.add_argument(
        "--run-mjpeg-test",
        dest="run_mjpeg_test",
        default=False,
        action=argparse.BooleanOptionalAction,
        help="Add a stream which tests the mjpeg capability",
    )
    parser.add_argument(
        "--export-dpu",
        dest="export_dpu",
        default=False,
        help="Export DPU file",
    )

    return parser.parse_args()

# attach systems depending on mode
def add_dummy_systems(vehicle):
    from fasimo.vehicle.sensors.camera import CameraDummy
    from fasimo.vehicle.sensors.tachometer import TachometerDummy
    from fasimo.vehicle.sensors.odometer import OdometerDummy
    from fasimo.vehicle.assistants.acc import ACCAssistantDummy
    vehicle.add_system("camera", CameraDummy())
    vehicle.add_system("tachometer", TachometerDummy())
    vehicle.add_system("odometer", OdometerDummy())
    vehicle.add_system("acc", ACCAssistantDummy())

def add_videosim_systems(vehicle, platform, path):
    from fasimo.extras.videosim import VideosimCapability, VideosimCamera, VideosimTachometer, VideosimOdometer, VideosimACC
    platform.add_capability(VideosimCapability(path=path))
    vehicle.add_system("camera", VideosimCamera())
    vehicle.add_system("tachometer", VideosimTachometer())
    vehicle.add_system("odometer", VideosimOdometer())
    vehicle.add_system("acc", VideosimACC())

def add_silab_systems(vehicle, platform):
    from fasimo.extras.silab import SilabCapability, SilabTachometer, SilabACCAssistant, SilabCamera
    from fasimo.vehicle.sensors.odometer import IntegratingOdometer
    platform.add_capability(SilabCapability(SILAB_CONN_HOST, SILAB_CONN_PORT))
    vehicle.add_system("camera", SilabCamera())
    vehicle.add_system("tachometer", SilabTachometer())
    vehicle.add_system("odometer", IntegratingOdometer())
    vehicle.add_system("acc", SilabACCAssistant())

def add_fasimo_systems(vehicle, platform):
    from fasimo.extras.fasimo import FasimoFrontCamera
    from fasimo.vehicle.sensors.tachometer import TachometerDummy
    from fasimo.vehicle.sensors.odometer import IntegratingOdometer
    from fasimo.vehicle.assistants.acc import ACCAssistantDummy
    vehicle.add_system("camera", FasimoFrontCamera())
    vehicle.add_system("tachometer", TachometerDummy())
    vehicle.add_system("odometer", IntegratingOdometer())
    vehicle.add_system("acc", ACCAssistantDummy())


def add_displays(vehicle, platform):
    from fasimo.video import MJPEGVideoSink
    from fasimo.vehicle.components.display import ImageDisplaySink
    if (flaskmjpeg := platform.get_capability(FlaskMJPEG)) is not None:
        if (stream_diagnostic := flaskmjpeg.start_stream("diagnostic")) is not None:
            vehicle.add_system("diagnostic", ImageDisplaySink(MJPEGVideoSink(stream_diagnostic), width=800, height=600))
        else:
            Logger.warning("Vehicle Setup", "MJPEG Stream 'diagnostic' already in use")

        if (stream_dashboard := flaskmjpeg.start_stream("dashboard")) is not None:
            vehicle.add_system("dashboard", ImageDisplaySink(MJPEGVideoSink(stream_dashboard), width=800, height=600))
        else:
            Logger.warning("Vehicle Setup", "MJPEG Stream 'dashboard' already in use")
    else:
        Logger.warning("Vehicle Setup", "FlaskMJPEG capability is not set, cannot attach streams")
    
if __name__ == "__main__":
    
    # Setup logging to file, clear log every time (use filemode="a" for append instead)
    basicConfig(filename=LOGFILE_PATH,
        filemode='w+',
        format='%(asctime)s,%(msecs)03d %(name)s %(levelname)s %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        level=LOGLVL_DEBUG)
    
    args = parse_args()
    APP_MODE = str(args.mode)
    APP_RUN  = bool(args.run_app)
    VIDEO_PATH = str(args.video)
    CONN_HOSTNAME   = str(args.host)
    SILAB_CONN_HOST = str(args.silab_host)
    SILAB_CONN_PORT = int(args.silab_port)
    EXPORT_DPU = bool(args.export_dpu)
    FLASK_CONN_PORT = int(args.flask_port)
    RUN_MJPEG_TEST = bool(args.run_mjpeg_test)

    # Create default platform and vehicle
    from studilib.studi_setup import make_vehicle, get_presenter
    vehicle = make_vehicle()

    from fasimo.platform import Platform
    from fasimo.platform.caps.ui import TextualApp
    from fasimo.platform.caps.fasimo import VehicleSimulation
    from fasimo.platform.caps.flask import FlaskServer, FlaskMJPEG
    from fasimo.nn.engines.tfcnn import TensorflowCapability
    from fasimo.nn.engines.yolov5 import YoloV5Capability
    platform = Platform()
    platform.add_capability(FlaskServer("StudiADAS", host=CONN_HOSTNAME, port=5000))
    platform.add_capability(FlaskMJPEG("/streams"))
    platform.add_capability(VehicleSimulation(vehicle))
    platform.add_capability(YoloV5Capability())
    platform.add_capability(TensorflowCapability(suppress_errors=True))

    # attach app if required
    if APP_RUN:
        from fasimo.apps import VehicleControlApp
        from fasimo.apps.vehicle.presenter import AVAILABLE_PRESENTER
        AVAILABLE_PRESENTER.extend(get_presenter())
        app = VehicleControlApp(vehicle)
        platform.add_capability(TextualApp(app))
        
    getLogger("MAIN").info("Loading system stack: " + APP_MODE)
    match APP_MODE:
        case "dummy":
            add_dummy_systems(vehicle)
        case "videosim":
            add_videosim_systems(vehicle, platform, path=VIDEO_PATH)
        case "silab":
            add_silab_systems(vehicle, platform)
        case "fasimo":
            add_fasimo_systems(vehicle, platform)

    # Platform capability to test the flask mjpeg streams
    if RUN_MJPEG_TEST:
        from fasimo.platform.caps.flask import FlaskMJPEGTest
        platform.add_capability(FlaskMJPEGTest())

    # start simulation runtime
    platform.initialize()
    add_displays(vehicle, platform)
    vehicle.initialize(platform)
        
    sim = platform.get_capability(VehicleSimulation)
    sim.set_fixed_rate(30) # simulate at ca. 30 fps
    sim.resume()

    if EXPORT_DPU:
        from fasimo.extras.silab import SilabCapability
        silab = platform.get_capability(SilabCapability)
        silab.get_connection().generate_dpu_file("dpu/fasimo-python.inc")
    
    if APP_RUN:
        app.run()
    else:
        from time import sleep
        while True:
            sleep(1)
        
    platform.shutdown()
