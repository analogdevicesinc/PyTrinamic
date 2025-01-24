################################################################################
# Copyright © 2025 Analog Devices Inc. All Rights Reserved.
# This software is proprietary to Analog Devices, Inc. and its licensors.
################################################################################

"""
This script configures and controls a motor using the TMC6460 evaluation board in voltage mode.
The script assumes that a BLDC motor is connected to the evaluation board.
"""

import time

from pytrinamic.connections import ConnectionManager
from pytrinamic.ic import TMC6460
from pytrinamic.evalboards import TMC6460_eval
from pytrinamic.tmcl import TMCLCommand

with ConnectionManager().connect() as my_interface:
    # This line is necessary to assign when autodetection in the Landungsbruecke fails.
    # This will be fixed in future firmware release.
    my_interface.send(TMCLCommand.ASSIGNMENT, 3, 0, 32)

    tmc6460_eval = TMC6460_eval(my_interface)

    # Motor setup
    print()
    print("Configuring motor settings...")
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTOR_TYPE.choice.BLDC)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.N_POLE_PAIRS, 4)

    # Check motor settings
    motor_type = tmc6460_eval.read(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTOR_TYPE)
    print(f"Motor type: {motor_type}")

    pole_pairs = tmc6460_eval.read(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.N_POLE_PAIRS)
    print(f"Pole pairs: {pole_pairs}")

    # ADC and CSA setup
    tmc6460_eval.write(TMC6460.REGMAP.MCC_ADC.CSA_GAIN.CSA_GAIN.choice.x1)

    # Gate driver setup
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.IREF_SEL.choice.INT_IREF)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.SLEW_RATE.choice.NO_LIMIT)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.LS_RES_ON.choice._50_mOhm)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.DRV_EN_BIT, 1)

    # PWM setup
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM_PERIOD.MAX_COUNT, 4800)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.SV_MODE.choice.HARMONIC)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.CHOP.choice.CENTERED)

    # Hall setup
    tmc6460_eval.write(TMC6460.REGMAP.HALL.HALL_CONFIG.HALL_MAP, 0)

    # Set ramper parameters for velocity movement
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_MODE.choice.RAMP_VELOCITY)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_USE_PHI_E, 1)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_EN, 1)
    tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A1.A1, 100)
    tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A2.A2, 200)
    tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A_MAX.A_MAX, 100)

    # Enable voltage control mode
    tmc6460_eval.write(TMC6460.REGMAP.EXT_CTRL.VOLTAGE.UD, 0)    
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTION_MODE.choice.VOLTAGE_EXT)

    # Start motor
    tmc6460_eval.write(TMC6460.REGMAP.EXT_CTRL.VOLTAGE.UD, 1500)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_VELOCITY_TARGET.PID_VELOCITY_TARGET, 2000)

    startTime = time.time()
    while (time.time() - startTime) < 5:
        time.sleep(0.1)

    # Stop motor
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_VELOCITY_TARGET.PID_VELOCITY_TARGET, 0)
    tmc6460_eval.write(TMC6460.REGMAP.EXT_CTRL.VOLTAGE.UD, 0)
