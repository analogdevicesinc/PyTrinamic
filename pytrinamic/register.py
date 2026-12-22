################################################################################
# Copyright © 2026 Analog Devices, Inc.
################################################################################
from __future__ import annotations  # start at python 3.7
from typing import Union
from enum import IntFlag
import inspect


class Access(IntFlag):
    R = 0x01  # read
    W = 0x02  # write
    RW = 0x03  # read/write
    D = 0x13  # read/write, separate functions/values for reading or writing
    RC = 0x21  # read, flag register (read to clear)
    RWC = 0x23  # read, flag register (write 1 to clear)

    def is_writable(self) -> bool:
        return Access.W in self


class RegisterSet:
    """
    This base class represents a RegisterSet, containing a list of Register groups.
    The groups are added in a derived class as object attributes.
    The base class supplies helper functions.
    """

    def groups(self) -> list[RegisterGroup]:
        """Returns a list of all the RegisterGroup attributes"""
        groups = []
        for key in self.__dir__():
            obj = getattr(self, key)
            if isinstance(obj, RegisterGroup):
                groups.append(obj)

        groups.sort(key=lambda x: x.registers()[0].address)

        return groups


class RegisterGroup:
    """
    This base class represents an RegisterGroup, containing a list of registers.
    The registers are added in a derived class as object attributes.
    It also contains convenience functions.

    :param channel: Is used for the Eval-System board channel information (mc: 0; drv:1)
    :param block: Is used for the register group's block information as used in the Read/Write register command.
    :param width: Denotes the width of the registers in bits.
    """

    def __init__(self, name, channel, block, width) -> None:
        self.name = name
        self.channel = channel
        if block is None:
            self.block = 0
        else:
            self.block = block
        if width is None:
            self.width = 32
        else:
            self.width = width

    def find(self, name: str):
        for register in self.registers():
            if register.name == name:
                return register

    def registers(self) -> list:
        """Returns a list of all the Register attributes."""
        registers = []
        for key in self.__dir__():
            obj = getattr(self, key)
            if isinstance(obj, Register):
                registers.append(obj)
        registers.sort(key=lambda x: x.address)

        return registers


class Field:
    """
    This class implements an instance of a field, that contains mask and shift data for a given register.
    It also contains convenience functions to handle all the bit operations.

    Fields should be instantiated as class-wide attributes for a given register.
    The address is contained only as data used by the RegisterAccess class.

    name: The name of this field.
    parent: The register that contains this field.
    access: The type of access of this field.
    mask: The binary mask without shift of this field.
    shift: The position of the field inside the register.
    signed: If the field is signed or not.
    """

    def __init__(self, name, parent, access, mask, shift, *, signed=False):
        self.name = name
        self.parent = parent
        self.access = access
        self.mask = mask
        self.shift = shift
        self.signed = signed

        # Regmaps will set this for any field containing choices
        self.choice = None

    def get(self, register_value: int) -> int:
        """Get the field value of a register value.

        This comes in handy if you want to read a register just once, and then extract multiple field values.
        """
        value = (register_value & self.mask) >> self.shift
        if self.signed:
            base_mask = self.mask >> self.shift
            sign_mask = base_mask & (~base_mask >> 1)
            value = (value ^ sign_mask) - sign_mask
        return value

    def set(self, register_value: int, new_field_value) -> int:
        """Change the field value of a register value.

        This comes in handy if you want to change multiple field values of a register in one write operation.
        """
        return (register_value & ~self.mask) | (new_field_value << self.shift)

    def is_in_bounds(self, value: Union[int, bool]) -> bool:
        """Check if the value is within the bounds of the field."""
        base_mask = self.mask >> self.shift
        if self.signed:
            return -base_mask // 2 <= value <= base_mask // 2
        else:
            return 0 <= value <= base_mask


class Register:
    """
    Abstract base class for register defined in map folders.

    The main purpose is to give these classes an easy way to set the value of a field for use with the bulk write functionality of the reg module.
    """

    def __init__(self, name, parent, access, address, signed=False) -> None:
        self.name = name
        self.parent = parent
        self.access = access
        self.address = address
        self.signed = signed

    def is_in_bounds(self, value: int) -> bool:
        if self.signed:
            return -(2 ** (self.parent.width - 1)) <= value <= 2 ** (self.parent.width - 1) - 1
        else:
            return 0 <= value <= 2**self.parent.width - 1

    def fields(self) -> list:
        """
        Returns a list of all the Field attributes.
        """
        fields = []
        for key in self.__dir__():
            obj = getattr(self, key)
            if isinstance(obj, Field):
                fields.append(obj)
        fields.sort(key=lambda x: x.shift)

        return fields


class Option:
    def __init__(self, value, parent, name=None) -> None:
        self.value = value
        self.parent = parent
        self.name = name


class Choice:
    def __init__(self, parent) -> None:
        self.parent = parent

    def options(self):
        return sorted(
            [member for name, member in inspect.getmembers(self) if isinstance(member, Option)],
            key=lambda x: x.value,
        )

    def get(self, value, default=None):
        """Extracts the option name from a value."""
        try:
            return self[value]
        # Note: Do not catch the value error in case of wrong value type
        except KeyError:
            return default

    def __getitem__(self, index):
        if isinstance(index, int):
            try:
                return next(option for option in self.options() if option.value == index)
            except StopIteration:
                raise KeyError(f"Unknown value {index} for choice {self.parent.name}!")
        elif isinstance(index, str):
            option = getattr(self, index, None)
            if not isinstance(option, Option):
                raise KeyError(
                    f"Invalid index: No option named {index} for choice {self.parent.name}!"
                )
            return option
        else:
            raise ValueError("Invalid index: Index is neither a string nor an integer")
