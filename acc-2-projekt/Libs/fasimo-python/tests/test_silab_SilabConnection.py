from pathlib import Path

def test_add_send_value():
    from fasimo.silab import SilabConnection

    sc = SilabConnection("127.0.0.1", 8081)

    sc.add_send_format("var1", "s.var1", "long")
    sc.add_send_format("var2", "s.var2", "string(32)")
    sc.add_send_format("var3", "s.var3", "float")

    sc.add_send_value("var1", 42)
    sc.add_send_value("var2", "Hello, World!")
    sc.add_send_value("var3", 3.14)

    assert sc._current_packing == {
        "s.var1": 42,
        "s.var2": "Hello, World!",
        "s.var3": 3.14
    }


def test_generate_dpu_file(tmp_path: Path):
    from fasimo.silab import SilabConnection

    HOST = "127.0.0.1"
    PORT = 8081
    DPU_INDEX = 200
    DPU_COMPUTER = "ASS"

    sc = SilabConnection(HOST, PORT, dpu_index=DPU_INDEX, dpu_computer=DPU_COMPUTER)

    sc.add_send_format("var1", "s.var1", "long")
    sc.add_send_format("var2", "s.var2", "string(32)")
    sc.add_send_format("var3", "s.var3", "float")

    sc.add_recv_format("var4", "s.var4", "double")
    sc.add_recv_format("var5", "s.var5", "string(16)")

    sc.generate_dpu_file(tmp_path / "test_dpu.inc")

    assert (tmp_path / "test_dpu.inc").is_file()

    dpu_text = f"""
    DPUSocket Socket {{
        Computer = {{{DPU_COMPUTER}}};
        Index = {DPU_INDEX};
        Family = "HSTrier";
        TreeviewGroup = "HSTrier";

        Socket_IsTCPIP = true;
        Socket_IsServer = true;
        Socket_IP = "{HOST}";
        SOCKET_PortSend = "{PORT}";
        Socket_PortReceive = "{PORT}";
        BigEndian = True;

        SendDefinition = ((var4, double), (var5, string(16)));
        ReceiveDefinition = ((var1, long), (var2, string(32)), (var3, float));
    }};

    Connections = {{
        Socket.var1 -> s.var1,
        Socket.var2 -> s.var2,
        Socket.var3 -> s.var3,
        s.var4 -> Socket.var4,
        s.var5 -> Socket.var5
    }};
    """
    
    dpu_text = "".join(dpu_text.split())    # remove all whitespace
    genereated_text = (tmp_path / "test_dpu.inc").read_text()
    genereated_text = "".join(genereated_text.split())

    assert dpu_text == genereated_text