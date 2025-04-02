################################################################################
# Copyright © 2025 Analog Devices Inc. All Rights Reserved.
# This software is proprietary to Analog Devices, Inc. and its licensors.
################################################################################

"""
Uploads hex-file to SRAM
"""

import time
import argparse
import os
import intelhex
from pytrinamic.connections import ConnectionManager
from pytrinamic.ic import TMC6460
from pytrinamic.evalboards import TMC6460_eval


with ConnectionManager().connect() as my_interface:
    tmc6460_eval = TMC6460_eval(my_interface)

    print("Configuring TMC6460...")

    parser = argparse.ArgumentParser()
    parser.add_argument("hexfile", type=argparse.FileType("r"), help="Hex file that needs to be uploaded")
    parser.add_argument('--verify', default="verify", choices=['yes', 'no'], help="To verify that contents "
                                                                                            "of program memory and "
                                                                                            "hex-file are equal")
    args = parser.parse_args()

    # Check the input file type
    if os.path.splitext(args.hexfile.name)[1] != ".hex":
        print(f"Input file is not a hex file ({args.hexfile})")
        exit(1)

    # load file
    hex_file = intelhex.IntelHex(args.hexfile)
    hex_file.padding = 0x00
    start_addr = hex_file.minaddr()
    end_addr = hex_file.maxaddr()/2

    # Download to TMC6460
    print("Downloading Hex File ...")
    address = start_addr
    index = start_addr
    failed = 0
    while address < end_addr:
        address_low = address & 0xff
        address_high = ((address >> 8) & 0x0f) | 0xb0
        data_low = hex_file[index]
        print("Data low %#x" % data_low)
        index += 1
        data_high = hex_file[index]
        print("Data high %#x" % data_high)
        index += 1
        print("Datagram: %#x" % ((address_high << 24) | (address_low << 16) | (data_high << 8)
              | data_low))

        tmc6460_eval.write(TMC6460.REGMAP.PELICAN.COMMAND, (address_high << 24) | (address_low << 16) | (data_high << 8)
                           | data_low)
        if args.verify == "yes":
            address_high = ((address >> 8) & 0x0f) | 0xC0
            tmc6460_eval.write(TMC6460.REGMAP.PELICAN.COMMAND, (address_high << 24) | (address_low << 16))
            value = tmc6460_eval.read(TMC6460.REGMAP.PELICAN.RESPONSE_1)
            value = value & 0xffff
            print("Data read from memory: %#x" % tmc6460_eval.read(TMC6460.REGMAP.PELICAN.RESPONSE_1))

            if (data_high != (value >> 8)) or (data_low != (value & 0xff)):
                print("Content does not match!")
                failed = 1
                break
        address += 1
    if args.verify == "yes" and failed == 0:
        print("Verification successful: contents of program memory and hex-file are equal!")
    if failed == 0:
        print("Start program in TM10 program memory ...")

    # Start program in TM10 memory
    tmc6460_eval.write(TMC6460.REGMAP.PELICAN.COMMAND, 0xff000000)
    time.sleep(0.05)
    # Get bootloader version
    tmc6460_eval.write(TMC6460.REGMAP.PELICAN.COMMAND, 0xaa000000)
    print("Bootloader version: %#x" % tmc6460_eval.read(TMC6460.REGMAP.PELICAN.RESPONSE_1))







