
def test_silab_type_to_c_type():
    from fasimo.silab import SilabProtocol

    assert SilabProtocol._silab_type_to_c_type("string(10)") == "10s"
    assert SilabProtocol._silab_type_to_c_type("long") == "l"
    assert SilabProtocol._silab_type_to_c_type("longlong") == "q"
    assert SilabProtocol._silab_type_to_c_type("ulonglong") == "Q"
    assert SilabProtocol._silab_type_to_c_type("float") == "f"
    assert SilabProtocol._silab_type_to_c_type("double") == "d"


def test_c_type_to_silab_type():
    from fasimo.silab import SilabProtocol

    assert SilabProtocol._c_type_to_silab_type("10s") == "string(10)"
    assert SilabProtocol._c_type_to_silab_type("l") == "long"
    assert SilabProtocol._c_type_to_silab_type("q") == "longlong"
    assert SilabProtocol._c_type_to_silab_type("Q") == "ulonglong"
    assert SilabProtocol._c_type_to_silab_type("f") == "float"
    assert SilabProtocol._c_type_to_silab_type("d") == "double"

def test_add_package():
    from fasimo.silab import SilabProtocol, Package

    protocol = SilabProtocol(big_endian=True)
    protocol.add_package("test1", "long")
    protocol.add_package("test2", "string(10)")
    protocol.add_package("test3", "float")

    assert len(protocol) == 3
    assert protocol.packages[0] == Package(name="test1", ctype="l")
    assert protocol.packages[1] == Package(name="test2", ctype="10s")
    assert protocol.packages[2] == Package(name="test3", ctype="f")

def test_get_package_str():
    from fasimo.silab import SilabProtocol

    protocol = SilabProtocol(big_endian=True)
    protocol.add_package("test1", "long")
    protocol.add_package("test2", "string(10)")
    protocol.add_package("test3", "float")

    # NOTE: Silab interchaned big and little endian
    assert protocol._get_package_str() == "<l10sf"

    protocol_le = SilabProtocol(big_endian=False)
    protocol_le.add_package("test1", "long")
    protocol_le.add_package("test2", "string(10)")
    protocol_le.add_package("test3", "float")

    # NOTE: Silab interchaned big and little endian
    assert protocol_le._get_package_str() == ">l10sf"