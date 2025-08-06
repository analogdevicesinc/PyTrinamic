################################################################################
# Copyright © 2025 Analog Devices Inc. All Rights Reserved.
# This software is proprietary to Analog Devices, Inc. and its licensors.
################################################################################
"""
This example script reads all registers and their fields from a TMC6460
evaluation board and exports the values to a text file or prints them to the console.
"""

from pytrinamic.connections import ConnectionManager
from pytrinamic.ic import TMC6460, RegisterGroup, Register, Field, Option, Choice, Access

from pytrinamic.evalboards import TMC6460_eval
from pytrinamic.tmcl import TMCLCommand
from datetime import datetime

EXCLUDE_R_ONLY = False  # Set to True to only show read/write registers
FILE_NAME = "TMC6460_register_export.txt"

with ConnectionManager().connect() as my_interface:
    # This line is necessary to assign when autodetection in the Landungsbruecke fails.
    # This will be fixed in future firmware release.
    my_interface.send(TMCLCommand.ASSIGNMENT, 3, 0, 32)

    tmc6460_eval = TMC6460_eval(my_interface)

    def export_registers(tmc6460_eval, to_file=True, file_name=FILE_NAME):
        output_lines = []
        output_lines.append("TMC6460 Register Export")
        output_lines.append(f"Date/Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        output_lines.append(f"No read only registers: {EXCLUDE_R_ONLY}")
        output_lines.append("===============================================================\n")

        # Iterate over all registers and their fields in the register map
        for group_name in [name for name in dir(TMC6460.REGMAP) if isinstance(getattr(TMC6460.REGMAP, name), RegisterGroup)]:
            group: RegisterGroup = getattr(TMC6460.REGMAP, group_name)
            for reg_name in [name for name in dir(group) if isinstance(getattr(group, name), Register)]:
                register: Register = getattr(group, reg_name)
                if EXCLUDE_R_ONLY and register.access == Access.R:
                    continue
                value = tmc6460_eval.read(register)
                output_lines.append(f"{group_name}.{reg_name} = 0x{value:08X}")
                for field_name in [name for name in dir(register) if isinstance(getattr(register, name), Field)]:
                    field: Field = getattr(register, field_name)
                    if EXCLUDE_R_ONLY and field.access == Access.R:
                        continue
                    field_value = tmc6460_eval.read(field)
                    if field.choice is not None:
                        choices: Choice = field.choice
                        field_choice = choices.get(field_value)
                        output_lines.append(f"    {field_name} = ({field_value} // {field_choice.name})")
                    else:
                        output_lines.append(f"    {field_name} = {field_value}")

        if to_file:
            with open(file_name, "w") as f:
                for line in output_lines:
                    f.write(line + "\n")
        else:
            for line in output_lines:
                print(line)

    # Usage:
    export_registers(tmc6460_eval, to_file=True)  # Write to file
    # export_registers(tmc6460_eval, to_file=False)  # Print to console
