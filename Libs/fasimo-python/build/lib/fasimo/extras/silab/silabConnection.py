from __future__ import annotations
from types import TracebackType
from typing import Optional

from .SilabSocket import SilabSocket
from .SilabProtocol import SilabProtocol

from pathlib import Path

msg_type = int | float | bool | bytes | str

class SilabConnection:
    
    def __init__(self, host: str, port: int, big_endian: bool = True, verbose: bool = False, dpu_index: int = 200, dpu_computer: str = "ASS") -> None:
        self._host = host
        self._port = port
        self._big_endian = big_endian
        self._send_protocol = SilabProtocol(self._big_endian)
        self._receive_protocol = SilabProtocol(self._big_endian)
        self._socket = SilabSocket(self._host, self._port, self._send_protocol, self._receive_protocol)

        self._dpu_index = dpu_index
        self._dpu_computer = dpu_computer

        self._name_to_silab_path: dict[str, str] = {}
        self._current_packing: dict[str, msg_type] = {}
        self._last_received: dict[str, msg_type] = {} 
        self._verbose = verbose

    def add_send_format(self, name: str, silab_path: str, type: str) -> None:
        """
        Registers a new send format for communication with SiLab.

        Args:
            name (str): Internal name for easier access.
            silab_path (str): The path in SILAB to the corresponding DPU value.
            type (str): The type of the package to be sent.

        Returns:
            None
        """
        self._send_protocol.add_package(name, type)
        self._name_to_silab_path[name] = silab_path
    
    def add_send_value(self, name: str, value: msg_type) -> None:
        """
        Sets the value for a registered variable to be sent to SILAB.
        The value is stored in the current state and will be transmitted each time send() is called.

        Args:
            name (str): The registered variable name.
            value (int | float | bool | str | bytes): The value to assign and send.

        Returns:
            None
        """
        if name not in self._name_to_silab_path.keys():
            raise KeyError(f"Name '{name}' not registered. Please add it using add_send_format() before sending a value.")
        
        self._current_packing[name] = value
        

    def add_recv_format(self, name: str, silab_path: str, type: str) -> None:
        """
        Registers a new receive format for communication with SiLab.

        Args:
            name (str): The name of the package to be received.
            type (str): The type of the package to be received.
        Returns:
            None
        """
        self._receive_protocol.add_package(name,  type)
        self._name_to_silab_path[name] = silab_path
    
    def send(self) -> None:
        """
        This method transmits data to SILAB.
        """

        self._socket.set_send_protocol(self._send_protocol)

        # if self._verbose:
        #     print(f"Sending: {self._current_packing}")

        #     for key in self._name_to_silab_path.values():
        #         if key not in self._current_packing:
        #             print(f"Warning: Key '{key}' not in current packing. It will be sent as default value.")

        self._socket.send_dict(self._current_packing)


    def receive(self) -> dict[str, msg_type]:
        """
        Receives a dict of data from SILAB and returns it.

        Returns:
            dict[str, silab_type]: The dictionary received from the SILAB.
        """
        self._last_received = self._socket.receive_dict()
        print(self._last_received)
        return self._last_received

    def get_last_received(self) -> dict[str, msg_type]:
        """
        Returns the last received dictionary from SILAB.

        Returns:
            dict[str, any]: The last received dictionary.
        """
        return self._last_received


    def connect(self) -> None:
        """
        Establishes a connection to the SILAB server.
        """
        self._socket.connect()

    def disconnect(self) -> None:
        """
        Closes the connection to the SILAB server.
        """
        self._socket.disconnect()

    def __enter__(self) -> SilabConnection:
        self.connect()
        return self

    def __exit__(self, exc_type: type[BaseException], exc_value: BaseException, traceback: TracebackType) -> bool:
        self.disconnect()

        if exc_type is not None:
            return False

        return True

    def _get_name_of_silab_path(self, silab_path: str) -> str:
        for name, path in self._name_to_silab_path.items():
            if path == silab_path:
                return name
        
        raise KeyError(f"Silab path '{silab_path}' not found in registered names.")

    def generate_dpu_file(self, output_path: Path) -> None:
        """
        Generates a DPU include file based on the current send and receive formats.

        Args:
            output_path (str): The path where the DPU description file will be saved.
        Returns:
            None
        """
        output_path = Path(output_path)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write("DPUSocket Socket {\n")
            f.write(f"\tComputer = {{{self._dpu_computer}}};\n")
            f.write(f"\tIndex = {self._dpu_index};\n")
            f.write("\tFamily = \"HSTrier\";\n")
            f.write("\tTreeviewGroup = \"HSTrier\";\n\n")
            f.write("\tSocket_IsTCPIP = true;\n")
            f.write("\tSocket_IsServer = true;\n")
            f.write(f"\tSocket_IP = \"{self._host}\";\n")
            f.write(f"\tSOCKET_PortSend = \"{self._port}\";\n")
            f.write(f"\tSocket_PortReceive = \"{self._port}\";\n")
            f.write(f"\tBigEndian = {self._big_endian};\n\n")
            
            send_def_str = self._receive_protocol.get_dpu_str_of_names_and_types()
            f.write(f"\tSendDefinition = { send_def_str };\n")

            recv_def_str = self._send_protocol.get_dpu_str_of_names_and_types()
            f.write(f"\tReceiveDefinition = { recv_def_str };\n")

            f.write("};\n\n")

            f.write("Connections = {\n")

            connections = ""
            print(self._send_protocol.get_tuple_of_names_and_silab_types())
            for name, _ in self._send_protocol.get_tuple_of_names_and_silab_types():
                connections += f"\tSocket.{ name }"
                connections += " -> "
                connections += f"{ self._name_to_silab_path[name] },\n"

            print(self._receive_protocol.get_tuple_of_names_and_silab_types())
            for name, _ in self._receive_protocol.get_tuple_of_names_and_silab_types():
                connections += f"\t{ self._name_to_silab_path[name] }"
                connections += " -> "
                connections += f"Socket.{ name },\n"
            
            connections = connections.rstrip(",\n") + "\n"
            f.write(connections)
            f.write("};\n")

        print("File was generated at:", output_path.absolute())
        # input("Please press Enter to continue, when SILAB is ready.")
        print("Continuing...")
