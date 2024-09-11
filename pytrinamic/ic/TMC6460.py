################################################################################
# Copyright © 2019 TRINAMIC Motion Control GmbH & Co. KG
# (now owned by Analog Devices Inc.),
#
# Copyright © 2023 Analog Devices Inc. All Rights Reserved.
# This software is proprietary to Analog Devices, Inc. and its licensors.
################################################################################

from ..ic import TMCIc
from .TMC6460map import TMC6460Map


class TMC6460(TMCIc):
    """TMC6460 - Fully Integrated FOC BLDC drive

    The TMC6460 is the first fully integrated Servo Drive IC
    including FOC controller, power stage, current sensing
    and feedback engine all in one chip. Highly integrated,
    the TMC6460 enables the design of FOC position /
    speed / torque motion control with unrivalled
    miniaturization.
    """
    
    def __init__(self, connection=None):
        super().__init__("TMC6460", self.__doc__)
        self._connection = connection
        self.register_map = TMC6460Map()
