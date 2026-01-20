def test_set_target_speed():
    pass
    # from fasimo.assistants import SilabACCAssistant
    # from fasimo.silab import SilabConnection
    # from fasimo.adas import ODD

    # conn = SilabConnection("localhost", 1234)
    # acc = SilabACCAssistant(conn, ODD(""))

    # acc.set_target_speed(50.0)
    # assert acc.target_speed_kmh == 50.0

def test_set_active():
    pass
    # from fasimo.assistants import SilabACCAssistant
    # from fasimo.silab import SilabConnection
    # from fasimo.adas import ODD

    # conn = SilabConnection("localhost", 1234)
    # acc = SilabACCAssistant(conn, ODD(""))

    # acc.set_active(True)
    # assert acc._active is True

    # acc.set_active(False)
    # assert acc._active is False

def test_order_of_generated_send_formats():
    pass
    # from fasimo.assistants import SilabACCAssistant
    # from fasimo.silab import SilabConnection
    # from fasimo.adas import ODD

    # conn = SilabConnection("localhost", 1234)
    # acc = SilabACCAssistant(conn, ODD(""))

    # formats = list(conn.send_formats.keys())
    # assert formats.index("target_speed_kmh") < formats.index("automation_active")

def test_order_of_generated_receive_formats():
    pass
    # from fasimo.assistants import SilabACCAssistant
    # from fasimo.silab import SilabConnection
    # from fasimo.adas import ODD

    # conn = SilabConnection("localhost", 1234)
    # acc = SilabACCAssistant(conn, ODD(""))

    # formats = list(conn.receive_formats.keys())
    # assert len(formats) == 0

def test_connection_with_silab():
    pass
    # from fasimo.assistants import SilabACCAssistant
    # from fasimo.silab import SilabConnection
    # from fasimo.adas import ODD

    # conn = SilabConnection("localhost", 1234)
    # acc = SilabACCAssistant(conn, ODD(""))

    # assert "target_speed_kmh" in conn.send_formats
    # assert "automation_active" in conn.send_formats