
def test_accoustic_signal_dummy():
    from fasimo.vehicle import Vehicle
    from fasimo.vehicle.components.accoustics import AccousticSignalDummy

    vehicle = Vehicle()

    signal = AccousticSignalDummy()
    signal.hook(vehicle)
    assert signal.current == signal.NAME_NONE_SOUND

    signal.play_tor_sound()
    assert signal.current == signal.NAME_TOR_SOUND

    signal.play_warning_sound()
    assert signal.current == signal.NAME_WARNING_SOUND

    signal.play_notification_sound()
    assert signal.current == signal.NAME_NOTIFICATION_SOUND

    signal.release()

def test_image_display_dummy():
    from fasimo.vehicle import Vehicle
    from fasimo.vehicle.components.display import ImageDisplayDummy

    vehicle = Vehicle()

    display = ImageDisplayDummy(640, 480)
    display.hook(vehicle)
    assert display.get_width() == 640
    assert display.get_height() == 480
    assert display.get_framebuffer().shape == (480, 640, 3)
    display.release()

def test_image_display_opencv():
    from fasimo.vehicle import Vehicle
    from fasimo.vehicle.components.display import ImageDisplayOpenCV
    import time

    vehicle = Vehicle()

    display = ImageDisplayOpenCV(320, 240, "Test Display")
    display.hook(vehicle)
    assert display.get_width() == 320
    assert display.get_height() == 240
    assert display.get_framebuffer().shape == (240, 320, 3)

    # Fill framebuffer with a color and show it
    for _ in range(2):
        display.get_framebuffer()[:, :] = [0, 255, 0]  # Green
        display.show()
        time.sleep(0.5)  # Wait to see the window

        display.get_framebuffer()[:, :] = [255, 0, 0]  # Blue
        display.show()
        time.sleep(0.5)  # Wait to see the window

    display.release()

def test_hazard_lights_dummy():
    from fasimo.vehicle import Vehicle
    from fasimo.vehicle.components.hazardlight import HazardLightsDummy

    vehicle = Vehicle()

    lights = HazardLightsDummy()
    lights.hook(vehicle)
    assert not lights.is_turned_on()

    lights.turn_on()
    assert lights.is_turned_on()

    lights.turn_off()
    assert not lights.is_turned_on()

    lights.release()

def test_status_indicator_light_dummy():
    from fasimo.vehicle import Vehicle
    from fasimo.vehicle.components.indicator import IndicatorLightDummy

    vehicle = Vehicle()

    light = IndicatorLightDummy("Test Indicator", "TI")
    light.hook(vehicle)
    assert not light.is_turned_on()

    light.turn_on()
    assert light.is_turned_on()

    light.turn_off()
    assert not light.is_turned_on()

    light.release()