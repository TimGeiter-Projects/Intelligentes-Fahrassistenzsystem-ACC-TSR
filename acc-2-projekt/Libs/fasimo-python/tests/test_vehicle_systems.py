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

def test_install_hook_is_called():
    from fasimo.vehicle import Vehicle

    class TestHookSystem(TestSystem):
        def __init__(self):
            super().__init__()
            self.hooked = False

        def hook(self, vehicle:Vehicle):
            self.hooked = True

    vehicle = Vehicle()
    system = TestHookSystem()
    vehicle.add_system('test', system)
    vehicle.initialize()
    assert system.hooked == True

def test_uninstall_release_is_called():
    from fasimo.vehicle import Vehicle

    class TestReleaseSystem(TestSystem):
        def __init__(self):
            super().__init__()
            self.released = False

        def release(self):
            self.released = True

    vehicle = Vehicle()
    system = TestReleaseSystem()
    vehicle.add_system('test', system)
    vehicle.initialize()
    vehicle.uninstall_system('test')
    assert system.released == True  

def test_step_simulation_executes_systems_in_order():
    # A <- B <- C
    from fasimo.vehicle import Vehicle

    class OrderedSystem(TestSystem):
        def __init__(self, name, execution_log):
            super().__init__()
            self.name = name
            self.execution_log = execution_log

        def compute(self):
            self.execution_log.append(self.name)

        def __repr__(self):
            return f"System({self.name})"

    execution_log = []
    vehicle = Vehicle()
    system_a = OrderedSystem('A', execution_log)
    system_b = OrderedSystem('B', execution_log)
    system_c = OrderedSystem('C', execution_log)

    system_b.link([system_a], [])
    system_c.link([system_b], [])

    vehicle.add_system('A', system_a)
    vehicle.add_system('B', system_b)
    vehicle.add_system('C', system_c)
    vehicle.initialize()
    vehicle.step_simulation()

    assert execution_log == ['A', 'B', 'C']

def test_step_simulation_executes_systems_in_order_two_in_middle():
    # A <- B0
    #  \       \
    #   <- B1 <- C
    from fasimo.vehicle import Vehicle

    class OrderedSystem(TestSystem):
        def __init__(self, name, execution_log):
            super().__init__()
            self.name = name
            self.execution_log = execution_log

        def compute(self):
            self.execution_log.append(self.name)

    execution_log = []
    vehicle = Vehicle()
    system_a  = OrderedSystem('A',  execution_log)
    system_b0 = OrderedSystem('B0', execution_log)
    system_b1 = OrderedSystem('B1', execution_log)
    system_c  = OrderedSystem('C',  execution_log)

    system_a.link([], [system_b0, system_b1])
    system_c.link([system_b0, system_b1], [])

    vehicle.add_system('A', system_a)
    vehicle.add_system('B', system_b0)
    vehicle.add_system('B1', system_b1)
    vehicle.add_system('C', system_c)
    vehicle.initialize()
    vehicle.step_simulation()

    assert execution_log[0] == 'A'
    assert execution_log[3] == 'C'
    assert set(execution_log[1:3]) == {'B0', 'B1'}