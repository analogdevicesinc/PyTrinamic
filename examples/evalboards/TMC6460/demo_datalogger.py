################################################################################
# Copyright © 2025 Analog Devices Inc. All Rights Reserved.
# This software is proprietary to Analog Devices, Inc. and its licensors.
################################################################################

from pytrinamic.connections import ConnectionManager
from pytrinamic.ic import TMC6460
from pytrinamic.evalboards import TMC6460_eval

with ConnectionManager().connect() as my_interface:

    tmc6460_eval = TMC6460_eval(my_interface)

    dl = tmc6460_eval.datalogger

    dl.config.samples_per_channel = 10
    dl.config.log_data = [
        TMC6460.REGMAP.CHIP.ID,
        TMC6460.REGMAP.MCC_ADC.IW_IU.IU,
    ]

    dl.start_logging()

    dl.wait_till_done()

    dl.download_log()

    print(dl.log.data["ID"].samples)
    print(dl.log.data["IW_IU.IU"].samples)
