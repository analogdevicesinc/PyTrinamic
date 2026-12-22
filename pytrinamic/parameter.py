################################################################################
# Copyright © 2026 Analog Devices, Inc.
################################################################################

import enum
import inspect


class ParameterGroup:
    class Category(enum.IntEnum):
        AXIS = enum.auto()
        GLOBAL = enum.auto()

    def __init__(self, name, category, block) -> None:
        self.name = name
        self.category = category
        self.block = block


class Parameter:
    class Access(enum.IntEnum):
        R = 0x01
        W = 0x02
        RW = 0x03
        RWE = 0x07

    class Datatype(enum.IntEnum):
        BOOLEAN = enum.auto()
        UNSIGNED = enum.auto()
        SIGNED = enum.auto()
        ENUM = enum.auto()
        FIELD = enum.auto()

    class Choice:
        def __init__(self, parent: "Parameter"):
            self.parent = parent

        def options(self):
            return [
                member
                for name, member in inspect.getmembers(self)
                if isinstance(member, Parameter.Option)
            ]

        def get(self, parameter_value):
            """Extracts the choice value from a parameter value."""
            try:
                return next(option for option in self.options() if option.value == parameter_value)
            except StopIteration:
                raise IndexError(
                    f"Unknown value {parameter_value} for choice parameter {self.parent.name}!"
                )

    class Option:
        def __init__(self, parent: "Parameter", value: int, name: str):
            self.parent = parent
            self.value = value
            self.name = name

    class Field:
        def __init__(self, parent: "Parameter", name: str, mask: int, shift: int):
            self.parent = parent
            self.name = name
            self.mask = mask
            self.shift = shift

        def get(self, parameter_value: int):
            """Extracts the field value from a parameter value."""
            return (parameter_value & self.mask) >> self.shift

        def set(self, parameter_value: int, new_field_value: int):
            """Sets the field value in a parameter value."""
            return (parameter_value & ~self.mask) | ((new_field_value << self.shift) & self.mask)

    def __init__(
        self,
        parent: ParameterGroup,
        name: str,
        index: int,
        access: "Parameter.Access",
        datatype: "Parameter.Datatype",
    ):
        self.parent = parent
        self.name = name
        self.index = index
        self.access = access
        self.datatype = datatype

    def __int__(self):
        return self.index

    @property
    def block(self):
        return self.parent.block

    @property
    def category(self):
        return self.parent.category
