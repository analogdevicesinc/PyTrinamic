#!/usr/bin/env python
################################################################################
# Copyright © 2026 Analog Devices, Inc.
################################################################################
"""
This script rotates the electrical field of a BLDC motor and checks the ABN
encoder position. For this purpose, the electrical fields angle and encoder
angle are plotted.

In addition to pytrinamic, this script needs matplotlib to be installed for
plotting.
"""

import time
from dataclasses import dataclass

from matplotlib import pyplot as plt

from pytrinamic.connections import ConnectionManager
from pytrinamic.ic import TMC6460
from pytrinamic.evalboards import TMC6460_eval

### Parameters #################################################################
N_POLE_PAIRS = 4

# ABN sensor pulses-per-rotation (PPR).
# Note that the TMC6460 uses counts-per-rotation (CPR = PPR*4) internally.
ABN_PPR = 1024

# Velocity in internal units.
OPENLOOP_VELOCITY = 4000
# Current in internal units.
OPENLOOP_CURRENT = 5000

# These are default PI values that are very conservative
PI_CURRENT_P = 200
# 0=NO_SHIFT, 1=RSHIFT_8.
PI_CURRENT_P_NORM = 1
PI_CURRENT_I = 250
# 0=NO_SHIFT, 1=RSHIFT_8.
PI_CURRENT_I_NORM = 1

################################################################################


@dataclass
class Sample:
    time_stamp: float
    value: int


@dataclass
class Record:
    abn_phi_e: Sample
    ramper_phi_e: Sample


def sample_values(tmc6460_eval):
    return Record(
        abn_phi_e=Sample(time.time(), tmc6460_eval.read(TMC6460.REGMAP.FEEDBACK.PHI_E)),
        ramper_phi_e=Sample(time.time(), tmc6460_eval.read(TMC6460.REGMAP.RAMPER.PHI_E.PHI_E)),
    )


samples: list[Record] = []

with ConnectionManager().connect() as my_interface:
    tmc6460_eval = TMC6460_eval(my_interface)

    # Motor setup
    print("Configuring motor settings...")
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTOR_TYPE.choice.BLDC)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.N_POLE_PAIRS, N_POLE_PAIRS)

    # ADC and CSA setup
    # Keep the default current-sense gain of x1.
    tmc6460_eval.write(TMC6460.REGMAP.MCC_ADC.CSA_GAIN.CSA_GAIN.choice.X1)

    # Gate driver setup
    # Use an external reference, which is more precise over temperature, instead
    # of the internal reference (default: 1).
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.USE_INTERNAL_R_REF, 0)
    # Increase the slew rate from the default of SR_200_V_PER_US.
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.SLEW_RATE.choice.SR_400_V_PER_US)
    # Use the lowest on-resistance to allow the widest current range (default:
    # RES_55_MOHM).
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.LS_RES_ON.choice.RES_55_MOHM)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.DRV_EN_BIT, 1)

    # PWM setup
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM_PERIOD.MAX_COUNT, 4800)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.SV_MODE.choice.HARMONIC)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.CHOP.choice.CENTERED)

    # ABN ENCODER SETUP

    # The 'ABN' register block should be used when connecting
    # an encoder to the ABN main pins, i.e., ENC_A, ENC_B, ENC_N.
    # Configure the encoder's CPR minus one.
    tmc6460_eval.write(TMC6460.REGMAP.ABN.CONFIG.CPR, (ABN_PPR * 4) - 1)
    # Set to 1 if the encoder direction is inverted.
    tmc6460_eval.write(TMC6460.REGMAP.ABN.CONFIG.INV_DIR, 0)

    # Channel A will be used for Phi E feedback
    tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_A.SRC_SEL_A.choice.ABN_1)
    # ABN_1 option makes use of value in register 'ABN.COUNT' as
    # feedback source, this option should be used for Phi E generation
    tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_A.CPR_INV_A, 2**24 // (ABN_PPR * 4))

    # Phi E generator
    # The encoder-to-electrical-angle ratio equals the pole-pair count for an
    # ABN encoder.
    tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.PHI_E_MUL_FACTOR, N_POLE_PAIRS)

    # Torque and flux PI
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_CONFIG.CURRENT_NORM_P, PI_CURRENT_P_NORM)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_CONFIG.CURRENT_NORM_I, PI_CURRENT_I_NORM)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_FLUX_COEFF.FLUX_P, PI_CURRENT_P)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_FLUX_COEFF.FLUX_I, PI_CURRENT_I)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_COEFF.TORQUE_P, PI_CURRENT_P)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_COEFF.TORQUE_I, PI_CURRENT_I)

    # Set ramper parameters for velocity movement
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_MODE.choice.RAMP_VELOCITY)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_USE_PHI_E, 1)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_EN, 1)
    tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A_MAX.A_MAX, 100)

    # Enable current control mode
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTION_MODE.choice.TORQUE)

    print("Starting motor...")
    # We use a flux current in openloop angle operation to avoid a 90° angle offset
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET.PID_FLUX_TARGET, OPENLOOP_CURRENT)
    tmc6460_eval.write(
        TMC6460.REGMAP.FOC.PID_VELOCITY_TARGET.PID_VELOCITY_TARGET, OPENLOOP_VELOCITY
    )

    start_time = time.time()
    while (time.time() - start_time) < 3:
        samples.append(sample_values(tmc6460_eval))
        time.sleep(0.1)

    # Stop motor
    print("Stopping motor...")
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_VELOCITY_TARGET.PID_VELOCITY_TARGET, 0)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET, 0)
    time.sleep(1)

    print("Turning system off...")
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTION_MODE.choice.PWM_OFF)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.DRV_EN_BIT, 0)


fig, axs = plt.subplots()
axs.plot(
    [sample.abn_phi_e.time_stamp - start_time for sample in samples],
    [sample.abn_phi_e.value for sample in samples],
    label="ABN Phi_e",
)
axs.plot(
    [sample.ramper_phi_e.time_stamp - start_time for sample in samples],
    [sample.ramper_phi_e.value for sample in samples],
    label="Ramper Phi_e",
)
plt.show()
