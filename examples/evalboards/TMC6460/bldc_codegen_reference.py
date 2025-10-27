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

### Generator settings #########################################################
# GENERATOR NOTE:
#    This section represents the UI settings that are part of the
#    summary page. Don't generate this section at all.
#    The generated code should not include any of the checks done
#    against GEN_SETTING_* variables - instead it should only generate
#    or not generate the relevant branches.

# This represents the UI dropdown to select what example the user wants
#GEN_SETTING_EXAMPLE_SELECTION = "OPENLOOP_ROTATION"
GEN_SETTING_EXAMPLE_SELECTION = "CLOSEDLOOP_TORQUE"
#GEN_SETTING_EXAMPLE_SELECTION = "CLOSEDLOOP_VELOCITY"
#GEN_SETTING_EXAMPLE_SELECTION = "CLOSEDLOOP_POSITION"

# We don't need to generate the primary feedback for the openloop example
GEN_SETTING_GENERATE_PRIMARY_FEEDBACK = GEN_SETTING_EXAMPLE_SELECTION != "OPENLOOP_ROTATION"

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
        SECONDARY_FEEDBACK = "primary" # Note: The wizard only supports "primary" right now!
        SECONDARY_USAGE = "velocity & position" # Note: Not supported in this script yet!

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

    class ABNConfigPage:
        INV_DIR = False
        CPR = 4096
        INIT_MODE = "FORCE_ZERO" # Note: This selection does not exist in the wizard right now. We'll add that sometime in the future

    class HallConfigPage:
        INV_DIR = True
        EXTRAPOLATION = True
        HALL_MAP = "VUW"
        INVERT_PIN_U = False
        INVERT_PIN_V = False
        INVERT_PIN_W = False
        PHI_E_OFFSET = 0

    class TestDrivePage:
        VOLTAGE_LIMIT = 23169
        TARGET_TORQUE = 2000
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

    if GEN_SETTING_GENERATE_PRIMARY_FEEDBACK:
        # GENERATOR_NOTE: Do not generate this if/else chain, only generate the needed block
        if Wizard.BasicPage.PRIMARY_FEEDBACK == "ABN":
            # Feedback engine - ABN feedback
            tmc6460_eval.write(TMC6460.REGMAP.ABN.CONFIG.INV_DIR, Wizard.ABNConfigPage.INV_DIR)
            tmc6460_eval.write(TMC6460.REGMAP.ABN.CONFIG.CPR, Wizard.ABNConfigPage.CPR - 1) # GENERATOR NOTE: The "- 1" should be part of the generated output
            tmc6460_eval.write(TMC6460.REGMAP.ABN.CONFIG.CLN, 0)

            # GENERATOR NOTE: ToDo: ABN N channel support

            # Feedback engine - Hall angle feedback via channel A
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_A.SRC_SEL_A.choice.ABN_1)
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_A.CPR_INV_A, 2**24 // Wizard.ABNConfigPage.CPR) # GENERATOR NOTE: Generate the equation here, don't just fill in the value
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.PHI_E_OFFSET.PHI_E_OFFSET, 0)
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.LUT.LOOKUP_A_EN, 0)
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.PHI_E_SRC.choice.LOOKUP_A)
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.PHI_E_MUL_FACTOR, Wizard.BasicPage.N_POLE_PAIRS)

            # Ensure the ramper does not override the feedback engine's PHI_E
            tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_USE_PHI_E, 0)
        elif Wizard.BasicPage.PRIMARY_FEEDBACK == "Hall":
            # Hall configuration
            tmc6460_eval.write(getattr(TMC6460.REGMAP.HALL.MAP_CONFIG.HALL_MAP.choice, Wizard.HallConfigPage.HALL_MAP))
            tmc6460_eval.write(TMC6460.REGMAP.CHIP.IO_CONFIG.INV_PIN_HALL_U, Wizard.HallConfigPage.INVERT_PIN_U)
            tmc6460_eval.write(TMC6460.REGMAP.CHIP.IO_CONFIG.INV_PIN_HALL_V, Wizard.HallConfigPage.INVERT_PIN_V)
            tmc6460_eval.write(TMC6460.REGMAP.CHIP.IO_CONFIG.INV_PIN_HALL_W, Wizard.HallConfigPage.INVERT_PIN_W)
            # Clear the hall error event after configuring the hall input
            tmc6460_eval.write(TMC6460.REGMAP.HALL.DIG_EVENTS, TMC6460.REGMAP.HALL.DIG_EVENTS.INVALID_SIGNAL_EVENT.mask)

            # Feedback engine - Hall angle feedback via channel A
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_A.SRC_SEL_A.choice.HALL)
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_A.CPR_INV_A, 2**24 // 6)
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.PHI_E_OFFSET.PHI_E_OFFSET, Wizard.HallConfigPage.PHI_E_OFFSET)
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.LUT.LOOKUP_A_EN, 0)
            # GENERATOR NOTE: Don't generate this if/else, just the taken branch
            if Wizard.HallConfigPage.EXTRAPOLATION:
                tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.PHI_E_SRC.choice.EXT_A)
            else:
                tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.PHI_E_SRC.choice.LOOKUP_A)
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.PHI_E_MUL_FACTOR, 1)

            # Ensure the ramper does not override the feedback engine's PHI_E
            tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_USE_PHI_E, 0)
        else:
            # GENERATOR NOTE:
            #    This exception is just a sanity check for running this reference script
            #    No need to generate this, as the IDE cannot have an invalid value for its dropdown ;)
            raise ValueError("Invalid selection for PRIMARY_FEEDBACK")

        # GENERATOR NOTE:
        #   Don't generate this if/else, or the if/elif/.../else chain after
        #   Only generate the right block of the chain depending on wizard selection.
        if Wizard.BasicPage.SECONDARY_FEEDBACK == "primary":
            secondary_feedback = Wizard.BasicPage.PRIMARY_FEEDBACK
        else:
            secondary_feedback = Wizard.BasicPage.SECONDARY_FEEDBACK
        if secondary_feedback == "ABN":
            # Feedback engine - ABN velocity feedback via channel B
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_B.SRC_SEL_B.choice.ABN_1_FREE)
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_B.CPR_INV_B, 256) # ToDo: This is going to be a tunable from the Velocity pages. For now hardcode this
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.LUT.LOOKUP_B_EN, 0)
        if secondary_feedback == "Hall":
            # Feedback engine - Hall velocity feedback via channel B
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_B.SRC_SEL_B.choice.HALL_COUNT)
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.CONF_CH_B.CPR_INV_B, 16384) # ToDo: This is going to be a tunable from the Velocity pages. For now hardcode this
            tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.LUT.LOOKUP_B_EN, 0)

        # Configure fast velocity meter
        tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.VELOCITY_FRQ_CONF.VELOCITY_SYNC_SRC, 0)   # ToDo: This is going to be a tunable from the Velocity pages. For now hardcode this
        tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.VELOCITY_FRQ_CONF.VELOCITY_SAMPLING, 0)   # ToDo: This is going to be a tunable from the Velocity pages. For now hardcode this
        tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.VELOCITY_FRQ_CONF.VELOCITY_SCALING, 6991) # 2^24/60,000,000 * f_PWM/(VEL_SAMPLING+1)

        # Configure slow velocity meter
        tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.VELOCITY_PER_CONF.POS_DEV_MIN, 1)        # ToDo: This is going to be a tunable from the Velocity pages. For now hardcode this
        tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.VELOCITY_PER_CONF.POS_DEV_TIMER, 0xFFF0) # ToDo: This is going to be a tunable from the Velocity pages. For now hardcode this
        tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.VELOCITY_PER_FILTER.FILTER_WIDTH, 3)     # ToDo: This is going to be a tunable from the Velocity pages. For now hardcode this

        # Select velocity & position source
        tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.VELOCITY_SRC.choice.LOOKUP_B) # ToDo: This will depend on Wizard.BasicPage.SECONDARY_USAGE
        tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.POSITION_SRC.choice.LOOKUP_B) # ToDo: This will depend on Wizard.BasicPage.SECONDARY_USAGE
        tmc6460_eval.write(TMC6460.REGMAP.FEEDBACK.OUTPUT_CONF.VELOCITY_SELECTION.choice.VELOCITY_PER)

    if GEN_SETTING_EXAMPLE_SELECTION == "OPENLOOP_ROTATION":
        ### Openloop rotation ######################################################
        # Set ramper parameters for openloop velocity movement
        tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_MODE.choice.RAMP_VELOCITY)
        tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_USE_PHI_E, 1)
        tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_EN, 1)
        tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A1.A1, 100)
        tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A2.A2, 200)
        tmc6460_eval.write(TMC6460.REGMAP.RAMPER.A_MAX.A_MAX, 100)

        # Enable current control mode
        print("Turning system on...")
        tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.DRV_EN_BIT, 1)
        tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.CHOP.choice.CENTERED)
        tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET, 0)
        tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTION_MODE.choice.TORQUE)

        # Apply torque and start moving the ramper
        print("Rotating motor...")
        # We use a flux current in openloop angle operation to avoid a 90° angle offset
        tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET.PID_FLUX_TARGET, Wizard.OpenloopWidget.OPENLOOP_CURRENT)
        tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_VELOCITY_TARGET.PID_VELOCITY_TARGET, Wizard.OpenloopWidget.OPENLOOP_VELOCITY)

        # Spin for a few seconds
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
        #tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.DRV_EN_BIT, 0) # ToDo: Don't generate this yet, lets have the wizard support DRV_EN better first
    elif GEN_SETTING_EXAMPLE_SELECTION == "CLOSEDLOOP_TORQUE":
        ### Torque mode operation ##################################################
        # Enable current control mode
        print("Turning system on...")
        tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.DRV_EN_BIT, 1)
        tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.PWM.CHOP.choice.CENTERED)
        tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET, 0)
        tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTION_MODE.choice.TORQUE)

        # GENERATOR NOTE: This below if condition is meant as "is ABN used at all?"
        if Wizard.BasicPage.PRIMARY_FEEDBACK == "ABN" or Wizard.BasicPage.SECONDARY_FEEDBACK == "ABN":
            # Initialize ABN feedback
            # GENERATOR NOTE: Don't generate this if/else, just the taken branch
            if Wizard.ABNConfigPage.INIT_MODE == "FORCE_ZERO":
                print("Initializing ABN feedback using forced zero method")
                # Set ramper for position mode and use it to generate a Phi E of 0
                tmc6460_eval.write(TMC6460.REGMAP.RAMPER.POSITION.POSITION, 0)
                tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_MODE.choice.RAMP_POSITION)
                tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_EN, 1)
                tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_USE_PHI_E, 1)

                # Apply a target flux to pull the motor into a known position
                tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET.PID_FLUX_TARGET, Wizard.OpenloopWidget.OPENLOOP_CURRENT)

                # Wait for motor to settle
                time.sleep(1)

                # Clear the ABN count, this ensures the encoder and the motor's Phi E are in sync
                tmc6460_eval.write(TMC6460.REGMAP.ABN.COUNT.COUNT, 0)

                # Turn off the flux input and resume closed loop operation
                tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET.PID_FLUX_TARGET, 0)
                tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.RAMP_USE_PHI_E, 0)

            else:
                # GENERATOR NOTE:
                #    This exception is just a sanity check for running this reference script
                #    No need to generate this, as the IDE cannot have an invalid value for its dropdown ;)
                raise ValueError("Invalid value for Wizard.ABNConfigPage.INIT_MODE")

            print("Encoder initialized")
            time.sleep(1)

        # Spin for a few seconds
        print("Applying forward torque...")
        tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET.PID_TORQUE_TARGET, Wizard.TestDrivePage.TARGET_TORQUE)
        rotation_time = 3
        start_time = time.time()
        while (time.time() - start_time) < rotation_time:
            actual_velocity = tmc6460_eval.read(TMC6460.REGMAP.FOC.PID_VELOCITY_ACTUAL)
            print("\tVelocity:", actual_velocity)
            time.sleep(0.2)

        # Stop motor
        print("Stopping motor...")
        tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET, 0)
        time.sleep(1)

        # Spin for a few seconds
        print("Applying backward torque...")
        tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET.PID_TORQUE_TARGET, -Wizard.TestDrivePage.TARGET_TORQUE)
        start_time = time.time()
        while (time.time() - start_time) < rotation_time:
            actual_velocity = tmc6460_eval.read(TMC6460.REGMAP.FOC.PID_VELOCITY_ACTUAL)
            print("\tVelocity:", actual_velocity)
            time.sleep(0.2)

        # Stop motor
        print("Stopping motor...")
        tmc6460_eval.write(TMC6460.REGMAP.FOC.PID_TORQUE_FLUX_TARGET, 0)
        time.sleep(1)

        print("Turning system off...")
        tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.MOTOR_MOTION.MOTION_MODE.choice.PWM_ON)
        #tmc6460_eval.write(TMC6460.REGMAP.MCC_CONFIG.GDRV.DRV_EN_BIT, 0) # ToDo: Don't generate this yet, lets have the wizard support DRV_EN better first

    print("Done!")