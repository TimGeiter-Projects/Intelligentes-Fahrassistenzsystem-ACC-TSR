from typing import Any
import numpy as np
from fasimo.vehicle import System, Vehicle
from fasimo.vehicle.sensors import Sensor

class SensorTestSystem(System):
    def __init__(self, dut:Sensor):
        super().__init__()
        self._sensor: Sensor = dut
        self._datum = None
    
    def get_datum(self) -> Any:
        return self._datum

    def hook(self, vehicle:Vehicle):
        pass

    def release(self):
        pass

    def report(self) -> str:
        return "SensorTestSystem operational"

    def compute(self) -> None:
        self._datum = self._sensor.read()

def test_camera_dummy():
    from fasimo.vehicle.sensors.camera import CameraDummy
    from fasimo.vehicle import Vehicle

    vehicle = Vehicle()
    camera = CameraDummy()
    testsys = SensorTestSystem(camera)
    
    testsys.link([camera],[])

    vehicle.add_system("Camera", camera)
    vehicle.add_system("Test", testsys)
    vehicle.initialize()

    assert testsys.get_datum() is None

    vehicle.step_simulation()

    assert testsys.get_datum() is not None # has output
    assert isinstance(testsys.get_datum(), type(camera.datatype()())) #out matches expected type
    assert isinstance(testsys.get_datum().bgr_data, np.ndarray) # has image data
    assert len(testsys.get_datum().bgr_data.shape) == 3  # is 3D array
    assert testsys.get_datum().bgr_data.shape[2] == 3 # has 3 channels
    assert testsys.get_datum().bgr_data.dtype == np.uint8 # is uint8 data type

def test_camera_dummy_test_image():
    from time import sleep
    from fasimo.vehicle.sensors.camera import CameraDummy
    from fasimo.vehicle.components.display import ImageDisplayOpenCV
    from fasimo.vehicle import Vehicle

    class CameraDisplayTestSystem(SensorTestSystem):
        def __init__(self, dut:Sensor, display:ImageDisplayOpenCV):
            super().__init__(dut)
            self._display = display

        def compute(self) -> None:
            super().compute()
            if self._datum is not None and self._datum.bgr_data is not None:
                self._display.get_framebuffer()[:,:,:] = self._datum.bgr_data

    vehicle = Vehicle()
    camera  = CameraDummy()
    display = ImageDisplayOpenCV(800, 600)
    adapter = CameraDisplayTestSystem(camera, display)

    adapter.link([camera],[display])

    vehicle.add_system("Camera", camera)
    vehicle.add_system("Adapter", adapter)
    vehicle.add_system("Display", display)
    vehicle.initialize()

    assert display.get_width() == 800
    assert display.get_height() == 600
    assert display.get_framebuffer().shape == (600, 800, 3)

    # opencv thread needs some time to start up
    vehicle.step_simulation()
    sleep(0.5)

    vehicle.step_simulation()
    sleep(1)

    assert camera.read() is not None
    assert camera.read().bgr_data is not None
    assert camera.read().bgr_data.shape == (600, 800, 3)
    assert not np.array_equal(camera.read().bgr_data[0, 0], [255, 255, 255])
    assert np.array_equal(camera.read().bgr_data, display.get_framebuffer())

def test_odometer_dummy():
    from fasimo.vehicle.sensors.odometer import OdometerDummy, OdometerDatum
    from fasimo.vehicle import Vehicle

    datum = OdometerDatum()

    vehicle = Vehicle()
    dut = OdometerDummy(datum)
    testsys = SensorTestSystem(dut)
    
    testsys.link([dut],[])

    vehicle.add_system("DUT", dut)
    vehicle.add_system("Test", testsys)
    vehicle.initialize()

    assert testsys.get_datum() is None

    test_distance = 100.0
    datum.distance_in_m = test_distance
    vehicle.step_simulation()
    assert abs(testsys.get_datum().distance_in_m - test_distance) < 0.1

    test_distance = 500.0
    datum.distance_in_m = test_distance
    vehicle.step_simulation()
    assert abs(testsys.get_datum().distance_in_m - test_distance) < 0.1

def test_tachometer_dummy():
    from fasimo.vehicle.sensors.tachometer import TachometerDummy, TachometerDatum
    from fasimo.vehicle import Vehicle

    datum = TachometerDatum()

    vehicle = Vehicle()
    dut = TachometerDummy(datum)
    testsys = SensorTestSystem(dut)
    
    testsys.link([dut],[])

    vehicle.add_system("DUT", dut)
    vehicle.add_system("Test", testsys)
    vehicle.initialize()

    assert testsys.get_datum() is None
    assert dut.datatype() is TachometerDatum

    test_velocity = 100.0
    datum.speed_in_kmh = test_velocity
    vehicle.step_simulation()
    assert abs(testsys.get_datum().speed_in_kmh - test_velocity) < 0.1

    test_velocity = 603.0 # compatibility with high speed rail (l0 series maglev)
    datum.speed_in_kmh = test_velocity
    vehicle.step_simulation()
    assert abs(testsys.get_datum().speed_in_kmh - test_velocity) < 0.1

def test_precipitation_dummy():
    from fasimo.vehicle.sensors.precipitation import PrecipitationDummy, PrecipitationDatum, PrecipitationValues
    from fasimo.vehicle import Vehicle

    datum = PrecipitationDatum(None)

    vehicle = Vehicle()
    dut = PrecipitationDummy(datum)
    testsys = SensorTestSystem(dut)
    
    testsys.link([dut],[])

    vehicle.add_system("DUT", dut)
    vehicle.add_system("Test", testsys)
    vehicle.initialize()

    assert testsys.get_datum() is None
    assert dut.datatype() is PrecipitationDatum
    assert dut.read() == datum

    test_precipitation = PrecipitationValues.DWD_LEICHT
    datum.precipitation_in_mmh = test_precipitation
    vehicle.step_simulation()
    assert testsys.get_datum().precipitation_in_mmh == test_precipitation

    test_precipitation = PrecipitationValues.DWD_EXTREM
    datum.precipitation_in_mmh = test_precipitation
    vehicle.step_simulation()
    assert testsys.get_datum().precipitation_in_mmh == test_precipitation

    test_precipitation = None
    datum.precipitation_in_mmh = test_precipitation
    vehicle.step_simulation()
    assert testsys.get_datum().precipitation_in_mmh == test_precipitation

def test_airtemperature_dummy():
    from fasimo.vehicle.sensors.airtemperature import AirTemperatureDummy, AirTemperatureDatum, AirTemperatureValues
    from fasimo.vehicle import Vehicle

    datum = AirTemperatureDatum(None)

    vehicle = Vehicle()
    dut = AirTemperatureDummy(datum)
    testsys = SensorTestSystem(dut)
    
    testsys.link([dut],[])

    vehicle.add_system("DUT", dut)
    vehicle.add_system("Test", testsys)
    vehicle.initialize()

    assert testsys.get_datum() is None
    assert dut.datatype() is AirTemperatureDatum
    assert dut.read() == datum

    test_airtemperature = AirTemperatureValues.EISGEFAHR
    datum.air_temperature_in_degC = test_airtemperature
    vehicle.step_simulation()
    assert testsys.get_datum().air_temperature_in_degC == test_airtemperature

    test_airtemperature = AirTemperatureValues.WARM
    datum.air_temperature_in_degC = test_airtemperature
    vehicle.step_simulation()
    assert testsys.get_datum().air_temperature_in_degC == test_airtemperature

    test_airtemperature = None
    datum.air_temperature_in_degC = test_airtemperature
    vehicle.step_simulation()
    assert testsys.get_datum().air_temperature_in_degC == test_airtemperature

def test_gps_dummy():
    from fasimo.vehicle.sensors.gps import GPSDummy, GPSDatum
    from fasimo.vehicle import Vehicle

    datum = GPSDatum()

    vehicle = Vehicle()
    dut = GPSDummy(datum)
    testsys = SensorTestSystem(dut)
    
    testsys.link([dut],[])

    vehicle.add_system("DUT", dut)
    vehicle.add_system("Test", testsys)
    vehicle.initialize()

    assert testsys.get_datum() is None
    assert dut.datatype() is GPSDatum

    test_position = (0, 0)
    datum.longitude = test_position[0]
    datum.latitude = test_position[1]
    vehicle.step_simulation()
    assert abs(testsys.get_datum().longitude - test_position[0]) < 0.01
    assert abs(testsys.get_datum().latitude  - test_position[1]) < 0.01

    test_position = (49.76841962302379, 6.628298794609435)
    datum.longitude = test_position[0]
    datum.latitude = test_position[1]
    vehicle.step_simulation()
    assert abs(testsys.get_datum().longitude - test_position[0]) < 0.01
    assert abs(testsys.get_datum().latitude  - test_position[1]) < 0.01

    test_position = (51.55782783276051, 5.09310323282574)
    datum.longitude = test_position[0]
    datum.latitude = test_position[1]
    vehicle.step_simulation()
    assert abs(testsys.get_datum().longitude - test_position[0]) < 0.01
    assert abs(testsys.get_datum().latitude  - test_position[1]) < 0.01
