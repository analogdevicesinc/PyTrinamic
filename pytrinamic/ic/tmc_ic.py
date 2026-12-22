################################################################################
# Copyright © 2019 TRINAMIC Motion Control GmbH & Co. KG
# (now owned by Analog Devices, Inc.),
#
# Copyright © 2023 Analog Devices, Inc.
################################################################################
from __future__ import annotations      #start at python 3.7
from typing import Optional, Union
from abc import ABC, abstractmethod

from pytrinamic.register import Access, RegisterSet, RegisterGroup, Register, Field, Option, Choice


class TMCIc(object):

    def __init__(self, name, info):
        self.__name = name
        self.__info = info

    def get_name(self):
        return self.__name

    def get_info(self):
        return self.__info


class RegisterApiDevice(ABC):

    def read(self, read_target: Union[Register, Field]) -> int:
        """Generic read function to read a register or a field within a register

        :param read_target: This is the main differentiating argument:
            - If read_target is a Register object, we do a register read.
            - If read_target is a Field object, we do a field read.
        """
        if isinstance(read_target, Field):
            # Our target variable is a Field, we do field read in that case
            register_address = read_target.parent.address
            register_block = read_target.parent.parent.block
            register_content = self.read_register(register_address, register_block)
            return read_target.get(register_content)  # Mask and shift is done in the Field.get function

        elif isinstance(read_target, Register):
            # Our target has the attributes of a register, we do register read in that case
            signed = bool(read_target.signed)
            register_address = read_target.address
            register_block = read_target.parent.block
            return self.read_register(register_address, register_block, signed=signed)

        else:
            # Our target is neither a Register nor a Field.
            raise ValueError(
                f"Argument read_target {read_target} does not appear to be either a Register, or a Field."
            )

    def write(self, write_target: Union[Register, Field, Option], value: Optional[Union[int, bool]] = None, *, omit_bounds_check=False, omit_permission_checks=False) -> int:
        """Generic write function, to write a register or a field within a register

        :param write_target: This is the main differentiating argument:
            - If write_target is a Option object, we do a field write.
            - If write_target is a Field object, we do a field write.
            - If write_target is a Register object, we do a register write.
        """
        if isinstance(write_target, Option) and (value == None):
            # Our target variable is a Option, we do a field write in that case
            return self.write(write_target.parent, write_target.value)
        if isinstance(write_target, Field) and isinstance(value, int):
            # Our target variable is a Field, we do field read in that case

            if not omit_permission_checks:
                if not write_target.access.is_writable():
                    raise PermissionError(f"Field {write_target.name} has no write permission!!")

            if not omit_bounds_check:
                if not write_target.is_in_bounds(value):
                    raise ValueError(f"Input value {value} is not in the allowed value range!")

            if write_target.access == Access.RWC:
                if any([x.access == Access.RW for x in write_target.parent.fields()]):
                    raise NotImplementedError("Registers mixing RWC and RW are not supported yet")

                register_content_new = (value << write_target.shift) & write_target.mask
                self.write_register(write_target.parent.address, write_target.parent.parent.block, register_content_new)
                return register_content_new

            register_address = write_target.parent.address
            register_block = write_target.parent.parent.block
            register_content_old = self.read_register(register_address, register_block)
            register_content_new = write_target.set(register_content_old, value)  # Mask and shift is done in the Field.set function
            self.write_register(register_address, register_block, register_content_new)
            return register_content_new

        elif isinstance(write_target, Register) and isinstance(value, int):
            # Our target has the attributes of a register, we do register write in that case

            if not omit_permission_checks:
                if not write_target.access.is_writable():
                    raise PermissionError(f"Register {write_target.name} has no write permission!!")

            if not omit_bounds_check:
                if not write_target.is_in_bounds(value):
                    raise ValueError(f"Input value {value} is not in the allowed value range!")

            register_address = write_target.address
            register_block = write_target.parent.block
            return self.write_register(register_address, register_block, value)

        else:
            # Our target is neither a Register nor a Field, nor Option.
            raise ValueError(
                f"Argument write_target {write_target} does not appear to be either a Register, Field or Option, or the value is invalid."
            )

    @abstractmethod
    def read_register(self, register_address: int, block: int, signed: bool = False):
        raise NotImplementedError

    @abstractmethod
    def write_register(self, register_address: int, block: int, value: int):
        raise NotImplementedError
