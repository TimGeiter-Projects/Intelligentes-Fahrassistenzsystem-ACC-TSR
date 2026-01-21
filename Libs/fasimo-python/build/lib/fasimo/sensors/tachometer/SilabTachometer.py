from ...silab.SilabConnection import SilabConnection

class SilabTachometer:
    def __init__(self, conn: SilabConnection):
        self.conn = conn
        self.conn.add_recv_format("v_kmh", "VDyn.v_kmh", "float")

    def get_currrent_v_kmh(self):
        return self.conn.get_last_received()["v_kmh"]