from __future__ import annotations
from types import TracebackType
from socket import socket, AF_INET, SOCK_STREAM

from fasimo.extras.silab.SilabProtocol import SilabProtocol


class SilabSocket():
    """
    SilabSocket provides a context-managed TCP socket interface for sending and receiving messages
    using custom SilabProtocol objects for serialization and deserialization.
    """
    _RECV_BYTES = 1024

    def __init__(self, host: str, port: int, send_protocol: SilabProtocol, receive_protocol: SilabProtocol) -> None:
        """
        Initializes a SilabSocket instance with the specified host, port, and communication protocols.

        Args:
            host (str): The hostname or IP address to connect to.
            port (int): The port number to connect to.
            send_protocol (SilabProtocol): The protocol used for sending data.
            receive_protocol (SilabProtocol): The protocol used for receiving data.
        """
        self._host: str = host
        self._port: int = port
        self._send_protocol: SilabProtocol = send_protocol
        self._receive_protocol: SilabProtocol = receive_protocol
        self._client: socket = None

    def __enter__(self) -> SilabSocket:
        self.connect()
        return self

    def __exit__(self, exc_type: type[BaseException], exc_value: BaseException, traceback: TracebackType) -> bool:
        self.disconnect()

        if exc_type is not None:
            return False

        return True

    def connect(self) -> None:
        """
        Establishes a TCP connection to the specified host and port using the defined send and receive protocols.

        Raises:
            SystemError: If either the send or receive protocol is not defined.
        """
        if self._send_protocol is None or self._receive_protocol is None:
            raise SystemError(
                "Tried to connect, but protocol was not defined. Set the protocol first.")
        else:
            self._socket = socket(AF_INET, SOCK_STREAM)
            self._socket.connect((self._host, self._port))

    def disconnect(self) -> None:
        """
        Closes the underlying socket connection.

        This method terminates the connection by closing the socket associated
        with this instance. After calling this method, the socket cannot be used
        for further communication.

        Raises:
            OSError: If an error occurs while closing the socket.
        """
        self._socket.close()

    def set_send_protocol(self, protocol: SilabProtocol) -> None:
        self._send_protocol = protocol

    def send(self, msg: tuple[int | float | bool | str | bytes]) -> None:
        """
        Sends a message through the socket according to the defined send protocol.

        Args:
            msg (tuple[int | float | bool | str | bytes]): 
                The message to send, as a tuple.

        Raises:
            ValueError: If the length of the message does not match the expected length defined by the send protocol.

        """
        if len(msg) != len(self._send_protocol):
            raise ValueError(
                f"Length of message ({len(msg)}) does not match the expected length of the SilabProtocol ({len(self._send_protocol)}).")
        self._socket.sendall(self._send_protocol.get_struct(msg))

    def send_dict(self, msg: dict[str, int | float | bool | str | bytes]) -> None:
        """
        Sends a message through the socket according to the defined send protocol.

        Args:
            msg (dict[str, int | float | bool | str | bytes]): 
                The message to send, as a dictionary mapping package names to their values.

        Raises:
            ValueError: If the number of keys in the message does not match the expected length defined by the send protocol.

        """
        if len(msg) != len(self._send_protocol):
            raise ValueError(
                f"Length of message ({len(msg)}) does not match the expected length of the SilabProtocol ({len(self._send_protocol)}).")

        self._socket.sendall(self._send_protocol.get_struct_dict(msg))

    def receive(self) -> tuple[int | float | bool | str | bytes]:
        """
        Receives a message from the socket and decodes it using the receive protocol.

        Returns:
            tuple[int | float | bool | str | bytes]: 
                A tuple containing the decoded message elements.
        """
        return self._receive_protocol.get_msg(self.receive_bytes())

    def receive_bytes(self, number_of_bytes = 1024) -> bytes:
        """
        Receives a fixed number of bytes from the underlying socket.

        Returns:
            bytes: The bytes received from the socket.

        Raises:
            socket.error: If an error occurs while receiving data.
        """
        return self._socket.recv(number_of_bytes)


    def receive_dict(self) -> dict[str, int | float | bool | str | bytes]:
        """
        Receives a message from the socket and decodes it into a dictionary using the receive protocol.

        Returns:
            dict[str, int | float | bool | str | bytes]: 
                A dictionary mapping package names to their corresponding values.
        """
        return self._receive_protocol.get_msg_dict(self.receive_bytes())