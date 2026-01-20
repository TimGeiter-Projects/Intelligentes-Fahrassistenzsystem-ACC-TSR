from fasimo.vehicle import System, Vehicle

class TestSystem(System):
    def __init__(self):
        super().__init__()
        self.dependencies = []

    def hook(self, vehicle:Vehicle):
        pass

    def release(self):
        pass

    def report(self) -> str:
        return "TestSystem operational"

    def compute(self) -> None:
        pass

def test_vehicle_matches_expectation():
    from fasimo.vehicle import Vehicle, VehicleSetup

    vehicle = Vehicle()
    vehicle.add_system('engine', TestSystem())
    vehicle.add_system('brakes', TestSystem())
    vehicle.initialize()

    setup = VehicleSetup({
        'engine': TestSystem,
        'brakes': TestSystem
    })

    assert setup.matches(vehicle) == True

def test_vehicle_does_not_match_expectation():
    from fasimo.vehicle import Vehicle, VehicleSetup

    vehicle = Vehicle()
    vehicle.add_system('engine', TestSystem())
    vehicle.add_system('brakes', TestSystem())
    vehicle.initialize()

    setup_missing = VehicleSetup({
        'engine': TestSystem,
        'transmission': TestSystem
    })

    assert setup_missing.matches(vehicle) == False

def test_resolution_of_systems():
    from fasimo.vehicle import Vehicle, VehicleSetup

    vehicle = Vehicle()
    engine = TestSystem()
    brakes = TestSystem()
    vehicle.add_system('engine', engine)
    vehicle.add_system('brakes', brakes)
    vehicle.initialize()

    setup = VehicleSetup({
        'engine': TestSystem,
        'brakes': TestSystem
    })

    assert setup.matches(vehicle) == True

    components = setup.get_systems(vehicle)
    assert components['engine'] is engine
    assert components['brakes'] is brakes

def test_resolution_returns_none_for_missing_system():
    from fasimo.vehicle import Vehicle, VehicleSetup

    vehicle = Vehicle()
    engine = TestSystem()
    vehicle.add_system('engine', engine)
    vehicle.initialize()

    setup = VehicleSetup({
        'engine': TestSystem,
        'brakes': TestSystem
    })

    assert setup.matches(vehicle) == False

    components = setup.get_systems(vehicle)
    assert components['engine'] is engine
    assert components['brakes'] is None