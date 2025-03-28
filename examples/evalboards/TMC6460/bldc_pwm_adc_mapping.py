################################################################################
# Copyright © 2025 Analog Devices Inc. All Rights Reserved.
# This software is proprietary to Analog Devices, Inc. and its licensors.
################################################################################

"""
This script configures the TMC6460 PWM and ADC system. It will then turn the
motor slowly to collect and plot ADC and PWM data.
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
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.CHOP.choice.CENTERED),

    # Hall setup
    tmc6460_eval.write(TMC6460.REGMAP.HALL.CONFIG.HALL_MAP, 0)  # (default=0)

    # Set ramper parameters for velocity movement
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_MODE, 1)  # 0=POSITION(default), 1=VELOCITY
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

    l_adc_u = list()
    l_adc_v = list()
    l_adc_w = list()

    l_pwm_u = list()
    l_pwm_v = list()
    l_pwm_w = list()
    times = list()

    print("Collecting data for 5 seconds..., please wait.")
    start_time = time.time()
    while (time.time() - start_time) < 5:
        # measure & log
        l_adc_u.append(tmc6460_eval.read(TMC6460.REGMAP.MCC_ADC.IW_IU.IU))
        l_adc_v.append(tmc6460_eval.read(TMC6460.REGMAP.MCC_ADC.IV.IV))
        l_adc_w.append(tmc6460_eval.read(TMC6460.REGMAP.MCC_ADC.IW_IU.IW))
        
        # scaled PWM values with added harmonic signal (if enabled)
        # centered around 0 to better visualize PWM and corresponding ADC tuples
        l_pwm_u.append(tmc6460_eval.read(TMC6460.REGMAP.FOC.PWM_V_U.PWM_U) - 0x7FFF)
        l_pwm_v.append(tmc6460_eval.read(TMC6460.REGMAP.FOC.PWM_V_U.PWM_V) - 0x7FFF)
        l_pwm_w.append(tmc6460_eval.read(TMC6460.REGMAP.FOC.PWM_W.PWM_W) - 0x7FFF)
        times.append(time.time() - start_time)

        time.sleep(0.01)

    # Stop motor
    print("The plot should shows six signals. The three voltages form the phases as well as the associated currents.")
    print("You should expect that the currents are in phase with the associated pwm signals.")
    print("The waveform of the pwm signals is due to the space vector modulation.")
    print("Change MCC_CONFIG.PWM.SV_MODE to see the effect.")

    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_VELOCITY_TARGET.PID_VELOCITY_TARGET, 0)
    tmc6460_eval.write(TMC6460.REGMAP.EXT_CTRL.VOLTAGE.UD, 0)

    # plot phase U
    fig, ax = plt.subplots()
    ax.plot(times, l_adc_u, 'r-', label='ADC_I_U')
    ax.plot(times, l_adc_v, 'b-', label='ADC_I_V')
    ax.plot(times, l_adc_w, 'k-', label='ADC_I_W')
    ax.plot(times, l_pwm_u, 'r--', label='PWM_U')
    ax.plot(times, l_pwm_v, 'b--', label='PWM_V')
    ax.plot(times, l_pwm_w, 'k--', label='PWM_W')
    ax.legend(loc='best')
    plt.show()
