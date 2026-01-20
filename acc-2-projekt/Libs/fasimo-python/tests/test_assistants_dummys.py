from typing import Any, Mapping

def test_asr_assistant_dummy():
    from fasimo.vehicle.assistants.asr import ASRAssistantDummy
    from fasimo.vehicle import Vehicle, VehicleSetup, ADAS

    class ASRTestSystem(ADAS):
        def __init__(self):
            super().__init__(VehicleSetup(), VehicleSetup({
                "ASR": ASRAssistantDummy
            }), None)
            self.target_state: bool = False

        def set_target_state(self, state: bool) -> None:
            self.target_state = state

        def update(self, **kwargs) -> Mapping[str, Any]:
            self._get_output("ASR").set_active(self.target_state)

    vehicle = Vehicle()
    system_asr  = ASRAssistantDummy(None)
    system_test = ASRTestSystem()

    vehicle.add_system("ASR", system_asr)
    vehicle.add_system("ASR Test", system_test)
    vehicle.initialize()

    system_test.set_target_state(False)
    vehicle.step_simulation()
    assert vehicle.get_system("ASR").is_active() is False

    system_test.set_target_state(False)
    vehicle.step_simulation()
    assert vehicle.get_system("ASR").is_active() is False

def test_tcs_assistant_dummy():
    from fasimo.vehicle.assistants.tcs import TCSAssistantDummy
    from fasimo.vehicle import Vehicle, VehicleSetup, ADAS

    class TCSTestSystem(ADAS):
        def __init__(self):
            super().__init__(VehicleSetup(), VehicleSetup({
                "TCS": TCSAssistantDummy
            }), None)
            self.target_state: bool = False


        def set_target_state(self, state: bool) -> None:
            self.target_state = state

        def update(self, **kwargs) -> Mapping[str, Any]:
            self._get_output("TCS").set_active(self.target_state)

    vehicle = Vehicle()
    system_tcs  = TCSAssistantDummy(None)
    system_test = TCSTestSystem()

    vehicle.add_system("TCS", system_tcs)
    vehicle.add_system("TCS Test", system_test)
    vehicle.initialize()

    system_test.set_target_state(False)
    vehicle.step_simulation()
    assert vehicle.get_system("TCS").is_active() is False

    system_test.set_target_state(False)
    vehicle.step_simulation()
    assert vehicle.get_system("TCS").is_active() is False

def test_acc_assistant_dummy():
    from fasimo.vehicle.assistants.acc import ACCAssistantDummy
    from fasimo.vehicle import Vehicle, VehicleSetup, ADAS

    class ACCTestSystem(ADAS):
        def __init__(self):
            super().__init__(VehicleSetup(), VehicleSetup({
                "ACC": ACCAssistantDummy
            }), None)
            self.target_state: bool = False
            self.target_speed: float = None

        def set_target_state(self, state: bool) -> None:
            self.target_state = state

        def set_target_speed(self, speed_kmh: float) -> None:
            self.target_speed = speed_kmh

        def update(self, **kwargs) -> Mapping[str, Any]:
            self._get_output("ACC").set_active(self.target_state)
            if self.target_speed is not None:
                self._get_output("ACC").set_target_speed(self.target_speed)

    vehicle = Vehicle()
    system_asr  = ACCAssistantDummy(None)
    system_test = ACCTestSystem()

    vehicle.add_system("ACC", system_asr)
    vehicle.add_system("ACC Test", system_test)
    vehicle.initialize()

    system_test.set_target_state(False)
    vehicle.step_simulation()
    assert vehicle.get_system("ACC").is_active() is False

    system_test.set_target_state(False)
    vehicle.step_simulation()
    assert vehicle.get_system("ACC").is_active() is False

    system_test.set_target_speed(100.0)
    vehicle.step_simulation()
    assert vehicle.get_system("ACC")._target_speed == 100.0

    system_test.set_target_speed(50.0)
    vehicle.step_simulation()
    assert vehicle.get_system("ACC")._target_speed == 50.0
