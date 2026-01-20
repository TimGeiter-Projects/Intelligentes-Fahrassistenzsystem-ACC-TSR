from __future__ import annotations

from dataclasses import dataclass
import struct
import re
import bisect
from typing import Optional

@dataclass
class Package:
    name: str
    ctype: str
    silab_type: str

msg_type = int | float | bool | bytes | str

class SilabProtocol():
    """
    Defines the protocol, which is used for the communication with SILAB.\n
    It has to match the defined protocol in the SILAB config file.\n
    Supported types are:
        - byte (1 byte)
        - ubyte (1 byte)
        - word (2 bytes)
        - uword (2 bytes)
        - long (4 bytes)
        - ulong (4 bytes)
        - longlong (8 bytes)
        - ulonglong (8 bytes)
        - float (4 bytes)
        - double (8 bytes)
        - string(n) (n bytes)

    Raises:
        ValueError: If the value of the package type is not supported.
    """

    _types_dict = {"byte": "b", "ubyte": "B", "word": "h", "uword": "H", "long": "l",
                   "ulong": "L", "longlong": "q", "ulonglong": "Q", "float": "f", "double": "d"}

    def __init__(self, big_endian: bool) -> None:
        self.packages: list[Package] = []
        self._big_endian = big_endian

    def __str__(self) -> str:
        return self.packages.__str__()

    def __len__(self) -> int:
        return len(self.packages)

    def add_package(self, name: str, silab_type: str) -> SilabProtocol:
        """
        Adds a package to the protocol with the specified name and type.

        Converts the provided type to its corresponding C type, appends the package
        information to the internal packages list, and updates the package string.

        Args:
            name (str): The name of the package to add.
            type (str): The type of the package, which will be converted to a C type.

        Returns:
            SilabProtocol: The current instance of SilabProtocol for method chaining.
        """
        ctype = self._silab_type_to_c_type(silab_type)
        bisect.insort(self.packages, Package(name, ctype, silab_type), key=lambda x: x.name)
        return self

    def _get_package_str(self) -> str:
        """
        Constructs and returns a format string for struct packing/unpacking based on the package definitions and endianness.

        The format string is built by iterating over the `self.packages` list, which contains tuples of (name, ctype),
        and concatenating the ctype values.

        Returns:
            str: The struct format string representing the package layout and endianness.
        """
        # Silab interchanged big and little endian, so we have to do it too...
        package_str = ">" if  self._big_endian else "<"
        for package in self.packages:
            package_str += package.ctype
        
        return package_str

    def get_tuple_of_names_and_silab_types(self):
        return tuple((p.name, p.silab_type) for p in self.packages)

    def _get_struct_of_msg(self, messages: tuple[msg_type]) -> bytes:
        messages_to_pack = []
        for msg in messages:
            if isinstance(msg, str):
                messages_to_pack.append(bytes(msg, encoding="utf-8"))
            else:
                messages_to_pack.append(msg)

        return struct.pack(self._get_package_str(), *messages_to_pack)

    def get_struct_dict(self, msg: Dict[str, msg_type]) -> bytes:
        """pack a struct from the given dictionary using the specified layout"""
        print("msg ", msg, " packages ", self.packages)
        values = [msg[key.name] for key in self.packages]
        return struct.pack(self._get_package_str(), *values)

    def get_msg_dict(self, bytz:bytes) -> Dict[str, msg_type]:
        result = {}
        rec_bytes = self.get_last_record_from_bytes(bytz)
        records = struct.unpack(self._get_package_str(), rec_bytes)
        for key, value in zip(self.packages, records):
            result[key.name] = value
        return result

    def get_last_record_from_bytes(self, data: bytes) -> Optional[bytes]:
        SIZE = struct.calcsize(self._get_package_str())
        complete = len(data) - (len(data) % SIZE)

        if complete < SIZE:
            return None  # no full record yet
        
        tail = data[complete - SIZE : complete]

        return tail

    def get_messages_from_bytes(self, data: bytes) -> Optional[tuple[msg_type]]:
        last_record = self.get_last_record_from_bytes(data)
        if last_record is None:
            return None

        records = struct.unpack(self._get_package_str(), last_record)
        messages = []
        for record in records:
            if isinstance(record, bytes):
                messages.append(record.decode("utf-8"))
            else:
                messages.append(record)
        
        return tuple(messages)

    @staticmethod
    def _silab_type_to_c_type(silab_type: str) -> str:
        try:
            return SilabProtocol._types_dict[silab_type]
        except KeyError:
            match = re.match(r"string\((\d+)\)", silab_type)
            if match:
                return match[1] + "s"
            else:
                raise ValueError(f"No matching Datatype found for {silab_type}.")
            
    @staticmethod
    def _c_type_to_silab_type(ctype: str) -> str:
        try:
            return {v: k for k, v in SilabProtocol._types_dict.items()}[ctype]
        except KeyError:
            match = re.match(r"(\d+)s", ctype)
            if match:
                return "string(" + match[1] + ")"
            else:
                raise ValueError(f"No matching Silab Datatype found for {ctype}.")
            
    def get_dpu_str_of_names_and_types(self) -> str:
        names_and_types = self.get_tuple_of_names_and_silab_types()

        # Change to Silab DPU format
        names_and_types_str = names_and_types.__str__().replace("'", "").replace("),)", "))")
        
        return names_and_types_str
