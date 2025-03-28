################################################################################
# Copyright © 2025 Analog Devices Inc. All Rights Reserved.
# This software is proprietary to Analog Devices, Inc. and its licensors.
################################################################################

"""
This script configures the TMC6460 and checks the hall sensor.
After configuration the motor is slowly turned to verify the correct config and wiring. 
The script assumes that a BLDC motor is connected to the evaluation board.
"""

import time
import matplotlib.pyplot as plt

from pytrinamic.connections import ConnectionManager
from pytrinamic.ic import TMC6460
from pytrinamic.evalboards import TMC6460_eval
from pytrinamic.tmcl import TMCLCommand

# # Uncomment these lines to enable logging of all communication
# import logging
# import sys
# logging.basicConfig(level=logging.DEBUG, stream=sys.stdout)
# # matplotlib and its dependencies can be noisy at the DEBUG level
# # Turn them down to not pollute our logging output
# logging.getLogger("matplotlib").setLevel(logging.WARN)
# logging.getLogger("PIL").setLevel(logging.WARN)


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

    # ADC and CSA setup
    tmc6460_eval.write(TMC6460.REGMAP.MCC_ADC.CSA_GAIN.CSA_GAIN.choice.X1) # (default: x1 gain)

    # Gate driver setup
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.IREF_SEL.choice.INT_IREF)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.SLEW_RATE.choice.SLEWRATE_400_V_PER_US)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.LS_RES_ON.choice.RES_50_MOHM) # (default: 50 mOhm) allows the widest current range
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.DRV_EN_BIT, 1)

    # PWM setup
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM_PERIOD.MAX_COUNT, 4800)  # f_pwm = 120MHz/max_count; 4800 -> 25kHz
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.SV_MODE.choice.HARMONIC)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.CHOP.choice.CENTERED)

    # Configuration of the feedback system
    # Map hall angle to PHI_CONVERTED_A
    tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_A.SRC_SEL_A.choice.HALL)
    tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_A.CPR_INV_A, (int)(2**24/6))
    tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.PHI_E_MUL_FACTOR, 1)  # Always 1 for HALL
    tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.PHI_E_OFFSET.PHI_E_OFFSET, 0)  # Reset an offset
    tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.PHI_E_SRC, 0)  # No extrapolator & CH_A used as FOC PHI_E

    # Hall configuration. Set Hall map zero according to your wiring
    tmc6460_eval.write(TMC6460.REGMAP.HALL.CONFIG.HALL_MAP, 0)    # Hall map 0

    # Set ramper parameters for velocity movement
    # This allows us to generate a ramp signal for the motor that can be used for commutation while
    # the feedback system is not fully configured.
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_MODE.choice.RAMP_VELOCITY)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_USE_PHI_E.choice.ENABLE)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_EN.choice.ENABLE)

    tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A1.A1, 100)
    tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A2.A2, 200)
    tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A_MAX.A_MAX, 100)

    # Enable voltage control mode
    # We configure the motor to be controlled by an external voltage source that determines the PWM duty cycle.
    tmc6460_eval.write(TMC6460.REGMAP.EXT_CTRL.VOLTAGE.UD, 0)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTION_MODE.choice.VOLTAGE_EXT)

    # Start motor
    # We set a target velocity of 2000 internal units and a target flux voltage of 1500 internal units.
    tmc6460_eval.write(TMC6460.REGMAP.EXT_CTRL.VOLTAGE.UD, 1500)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_VELOCITY_TARGET.PID_VELOCITY_TARGET, 2000)

    # At this stage the motor should start turning slowly.
    # Let us collect some data and plot the results to check the hall sensor.
    l_hall_phi_e = list()
    l_ramp_phi_e = list()
    times = list()
    
    print("Collecting data for 5 seconds..., please wait.")
    start_time = time.time()
    while (time.time() - start_time) < 5:
        # measure & log
        l_hall_phi_e.append(tmc6460_eval.read(TMC6460.REGMAP.FEEDBACK.PHI_CONVERTED.PHI_CONVERTED_A))
        l_ramp_phi_e.append(tmc6460_eval.read(TMC6460.REGMAP.RAMPER.PHI_E))
        times.append(time.time() - start_time)
        time.sleep(0.01)

    # Stop motor
    print("\n Stopping the motor and plotting the results.")
    print("The plot should shows two signals: RAMPER_PHI_E and HALL_PHI_E.")
    print("If the feedback is wired and configured correctly, the hall signal should match the ramper angel.")
    print("A low resolution for the hall signal is expected.")
    print("If the signals do not match, please check the wiring or change the configuration.")
    
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_VELOCITY_TARGET.PID_VELOCITY_TARGET, 0)
    tmc6460_eval.write(TMC6460.REGMAP.EXT_CTRL.VOLTAGE.UD, 0)

    fig, ax = plt.subplots()
    ax.plot(times, l_ramp_phi_e, 'b-', label='RAMPER_PHI_E')
    ax.plot(times, l_hall_phi_e, 'r-', label='HALL_PHI_E')
    ax.legend()
    ax.set_xlabel('Time [s]')
    ax.set_ylabel('PHI_E [internal units]')
    plt.show()
