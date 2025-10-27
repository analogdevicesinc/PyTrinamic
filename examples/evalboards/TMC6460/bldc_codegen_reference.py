################################################################################
# Copyright © 2025 Analog Devices Inc. All Rights Reserved.
# This software is proprietary to Analog Devices, Inc. and its licensors.
################################################################################
"""
This script serves as a reference for the TMCL-IDE code generation.
"""
# GENERATOR NOTE: Don't generate the lines above this one. Start with the comment under this line
# GENERATOR NOTE: Fill in the timestamp in teh comment below ;)
"""
Generated PyTrinamic setup script by Wizard for TMC6460
Generated at DD.MM.YYYY HH:MM:SS
"""

import time

from pytrinamic.connections import ConnectionManager
from pytrinamic.ic import TMC6460
from pytrinamic.evalboards import TMC6460_eval

# GENERATOR_NOTE: Do generate the commented out logging lines below as-is
# # Uncomment these lines to enable logging of all communication
# import logging
# import sys
# logging.basicConfig(level=logging.DEBUG, stream=sys.stdout)

### Parameters #################################################################
# GENERATOR NOTE: This class hierarchy represents the settings to be taken out
#                 of the wizard steps. Don't generate this section at all,
#                 don't copy the values!
class Wizard:
    class BasicPage:
        MOTOR_TYPE = "BLDC"
        N_POLE_PAIRS = 4
        PWM_MAXCNT = 4800

        PRIMARY_FEEDBACK = "ABN"
        SECONDARY_FEEDBACK = "primary"
        SECONDARY_USAGE = "velocity & position"

    class CSAPage:
        LS_RES_ON = "RES_50_MOHM"
        CSA_GAIN = "X1"
        USE_INTERNAL_R_REF = "EXT_IREF"
        TORQUE_LIMIT = 10537
        FLUX_LIMIT = 10537

    # This references the openloop widget present in multiple pages
    class OpenloopWidget:
        OPENLOOP_VELOCITY = 20000
        OPENLOOP_CURRENT  = 5000

    class CurrentPIPage:
        CURRENT_P = 364
        CURRENT_I = 2642
        CURRENT_P_NORM = 0
        CURRENT_I_NORM = 1

    class TestDrivePage:
        VOLTAGE_LIMIT = 23169
################################################################################

# GENERATOR NOTE: In the wizard, we generate the COM-Port into the ConnectionManager here
#                 I skipped it here to autodetect my port.
with ConnectionManager().connect() as my_interface:
    tmc6460_eval = TMC6460_eval(my_interface)

    # GENERATOR_NOTE:
    #    The "getattr" calls used below for choices is to allow this reference script to run.
    #    In the generated code, it should simply be:
    #        tmc6460_eval.write(TMC6460.REGMAP.<block>.<reg>.<field>.choice.<CHOICE_NAME>)

    ### Configuration ##########################################################
    # Ensure system is off before applying settings
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTION_MODE.choice.PWM_OFF)

    print("Configuring TMC6460...")

    # Motor setup
    tmc6460_eval.write(getattr(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTOR_TYPE.choice, Wizard.BasicPage.MOTOR_TYPE))
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.N_POLE_PAIRS, Wizard.BasicPage.N_POLE_PAIRS)

    # PWM setup
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM_PERIOD.MAX_COUNT, Wizard.BasicPage.PWM_MAXCNT)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.SV_MODE.choice.HARMONIC) # ToDo: Expose this setting in wizard? For now hardcode in generated code

    # ADC and CSA setup
    tmc6460_eval.write(getattr(TMC6460.REGMAP.MCC_CONFIG.GDRV.USE_INTERNAL_R_REF.choice, Wizard.CSAPage.USE_INTERNAL_R_REF))
    tmc6460_eval.write(getattr(TMC6460.REGMAP.MCC_CONFIG.GDRV.LS_RES_ON.choice, Wizard.CSAPage.LS_RES_ON))
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.SLEW_RATE.choice.SLEWRATE_400_V_PER_US) # ToDo: Expose this setting in wizard? For now hardcode in generated code
    tmc6460_eval.write(getattr(TMC6460.REGMAP.MCC_ADC.CSA_GAIN.CSA_GAIN.choice, Wizard.CSAPage.CSA_GAIN))

    # Limits
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_UQ_UD_LIMITS.PID_UQ_UD_LIMITS, Wizard.TestDrivePage.VOLTAGE_LIMIT)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_VELOCITY_LIMIT.PID_VELOCITY_LIMIT, 0x7FFFFFFF) # ToDo: This setting will probably be part of the later velocity PI page. For now, hardcode this
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_LIMITS.PID_FLUX_LIMIT, Wizard.CSAPage.FLUX_LIMIT)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_LIMITS.PID_TORQUE_LIMIT, Wizard.CSAPage.TORQUE_LIMIT)

    # Torque and flux PI
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_CONFIG.CURRENT_NORM_P, Wizard.CurrentPIPage.CURRENT_P_NORM)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_CONFIG.CURRENT_NORM_I, Wizard.CurrentPIPage.CURRENT_I_NORM)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_FLUX_COEFF.FLUX_P,     Wizard.CurrentPIPage.CURRENT_P)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_FLUX_COEFF.FLUX_I,     Wizard.CurrentPIPage.CURRENT_I)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_COEFF.TORQUE_P, Wizard.CurrentPIPage.CURRENT_P)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_COEFF.TORQUE_I, Wizard.CurrentPIPage.CURRENT_I)

    ### Openloop rotation ######################################################
    # Set ramper parameters for velocity movement
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_MODE.choice.RAMP_VELOCITY)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_USE_PHI_E, 1)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_EN, 1)
    tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A1.A1, 100)
    tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A2.A2, 200)
    tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A_MAX.A_MAX, 100)

    # Enable current control mode
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.DRV_EN_BIT, 1)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.CHOP.choice.CENTERED)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET, 0)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTION_MODE.choice.TORQUE)

    # Start motor
    print("Turning system on...")
    # We use a flux current in openloop angle operation to avoid a 90° angle offset
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET.PID_FLUX_TARGET, Wizard.OpenloopWidget.OPENLOOP_CURRENT)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_VELOCITY_TARGET.PID_VELOCITY_TARGET, Wizard.OpenloopWidget.OPENLOOP_VELOCITY)

    # Spin for a few seconds
    print("Rotating motor...")
    rotation_time = 5
    start_time = time.time()
    while (time.time() - start_time) < rotation_time:
        time.sleep(0.1)

    # Stop motor
    print("Stopping motor...")
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_VELOCITY_TARGET.PID_VELOCITY_TARGET, 0)
    tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET, 0)
    time.sleep(1)

    print("Turning system off...")
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTION_MODE.choice.PWM_ON)
    tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.DRV_EN_BIT, 0)

    print("Done!")