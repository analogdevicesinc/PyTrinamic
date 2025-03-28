################################################################################
# Copyright © 2025 Analog Devices Inc. All Rights Reserved.
# This software is proprietary to Analog Devices, Inc. and its licensors.
################################################################################

# This file was generated. Do not modify it manually!

from pytrinamic.ic import Access, RegisterGroup, Choice, Option, Field, Register


class TM10Map:

    def __init__(self, *, channel=None, block=None, width=None):
        self.CHIP = _CHIP(channel, block, width)
        self.CLK_CTRL = _CLK_CTRL(channel, block, width)
        self.ADC = _ADC(channel, block, width)
        self.MCC_ADC = _MCC_ADC(channel, block, width)
        self.MCC_CONFIG = _MCC_CONFIG(channel, block, width)
        self.FOC = _FOC(channel, block, width)
        self.BIQUAD = _BIQUAD(channel, block, width)
        self.RAMPER = _RAMPER(channel, block, width)
        self.EXT_CTRL = _EXT_CTRL(channel, block, width)
        self.FEEDBACK = _FEEDBACK(channel, block, width)
        self.ABN = _ABN(channel, block, width)
        self.ABN2 = _ABN2(channel, block, width)
        self.HALL = _HALL(channel, block, width)
        self.UART = _UART(channel, block, width)
        self.IO_CONTROLLER = _IO_CONTROLLER(channel, block, width)
        self.TM_OTP = _TM_OTP(channel, block, width)


class _CHIP(RegisterGroup):

    class _ID(Register):

        class _ID(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ID", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("ID", parent, access, address, signed)
            self.ID  =  self._ID(self,  Access.R,  0xFFFFFFFF,  0,  signed=False)

    class _VARIANT(Register):

        class _VARIANT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VARIANT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VARIANT", parent, access, address, signed)
            self.VARIANT  =  self._VARIANT(self,  Access.R,  0xFFFFFFFF,  0,  signed=False)

    class _REVISION(Register):

        class _REVISION(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REVISION", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _IS_FPGA(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.IS_IC    =  Option(0,  parent,  "IS_IC")
                    self.IS_FPGA  =  Option(1,  parent,  "IS_FPGA")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IS_FPGA", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        def __init__(self, parent, access, address, signed):
            super().__init__("REVISION", parent, access, address, signed)
            self.REVISION  =  self._REVISION(self,  Access.R,  0x7FFFFFFF,  0,   signed=False)
            self.IS_FPGA   =  self._IS_FPGA( self,  Access.R,  0x80000000,  31,  signed=False)

    class _DATE(Register):

        class _MINUTE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("MINUTE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HOUR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HOUR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DAY(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DAY", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _MONTH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("MONTH", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _YEAR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("YEAR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("DATE", parent, access, address, signed)
            self.MINUTE  =  self._MINUTE(self,  Access.R,  0x0000003F,  0,   signed=False)
            self.HOUR    =  self._HOUR(  self,  Access.R,  0x000007C0,  6,   signed=False)
            self.DAY     =  self._DAY(   self,  Access.R,  0x0000F800,  11,  signed=False)
            self.MONTH   =  self._MONTH( self,  Access.R,  0x000F0000,  16,  signed=False)
            self.YEAR    =  self._YEAR(  self,  Access.R,  0xFFF00000,  20,  signed=False)

    class _INPUTS_RAW(Register):

        class _PIN_ENC_A_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_A_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_ENC_B_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_B_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_ENC_N_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_N_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_HALL_U_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_U_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_HALL_V_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_V_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_HALL_W_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_W_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_REF_L_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_REF_L_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_REF_R_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_REF_R_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_SDI_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SDI_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_SDO_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SDO_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_SCK_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SCK_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_CSN_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_CSN_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_PWM_IN_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_PWM_IN_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_UART_RXD_RAW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_UART_RXD_RAW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_DRV_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_DRV_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENC_A(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENC_A", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENC_B(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENC_B", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENC_N(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENC_N", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENC2_A(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENC2_A", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENC2_B(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENC2_B", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENC2_N(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENC2_N", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_U(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_U", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_V(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_V", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_W(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_W", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _REF_L(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REF_L", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _REF_R(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REF_R", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _REF_H(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REF_H", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DIRECT_IN0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DIRECT_IN0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DIRECT_IN1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DIRECT_IN1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DIR_IN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DIR_IN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWM_IN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_IN", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("INPUTS_RAW", parent, access, address, signed)
            self.PIN_ENC_A_RAW     =  self._PIN_ENC_A_RAW(   self,  Access.R,  0x00000001,  0,   signed=False)
            self.PIN_ENC_B_RAW     =  self._PIN_ENC_B_RAW(   self,  Access.R,  0x00000002,  1,   signed=False)
            self.PIN_ENC_N_RAW     =  self._PIN_ENC_N_RAW(   self,  Access.R,  0x00000004,  2,   signed=False)
            self.PIN_HALL_U_RAW    =  self._PIN_HALL_U_RAW(  self,  Access.R,  0x00000008,  3,   signed=False)
            self.PIN_HALL_V_RAW    =  self._PIN_HALL_V_RAW(  self,  Access.R,  0x00000010,  4,   signed=False)
            self.PIN_HALL_W_RAW    =  self._PIN_HALL_W_RAW(  self,  Access.R,  0x00000020,  5,   signed=False)
            self.PIN_REF_L_RAW     =  self._PIN_REF_L_RAW(   self,  Access.R,  0x00000040,  6,   signed=False)
            self.PIN_REF_R_RAW     =  self._PIN_REF_R_RAW(   self,  Access.R,  0x00000080,  7,   signed=False)
            self.PIN_SDI_RAW       =  self._PIN_SDI_RAW(     self,  Access.R,  0x00000100,  8,   signed=False)
            self.PIN_SDO_RAW       =  self._PIN_SDO_RAW(     self,  Access.R,  0x00000200,  9,   signed=False)
            self.PIN_SCK_RAW       =  self._PIN_SCK_RAW(     self,  Access.R,  0x00000400,  10,  signed=False)
            self.PIN_CSN_RAW       =  self._PIN_CSN_RAW(     self,  Access.R,  0x00000800,  11,  signed=False)
            self.PIN_PWM_IN_RAW    =  self._PIN_PWM_IN_RAW(  self,  Access.R,  0x00001000,  12,  signed=False)
            self.PIN_UART_RXD_RAW  =  self._PIN_UART_RXD_RAW(self,  Access.R,  0x00002000,  13,  signed=False)
            self.PIN_DRV_EN        =  self._PIN_DRV_EN(      self,  Access.R,  0x00008000,  15,  signed=False)
            self.ENC_A             =  self._ENC_A(           self,  Access.R,  0x00010000,  16,  signed=False)
            self.ENC_B             =  self._ENC_B(           self,  Access.R,  0x00020000,  17,  signed=False)
            self.ENC_N             =  self._ENC_N(           self,  Access.R,  0x00040000,  18,  signed=False)
            self.ENC2_A            =  self._ENC2_A(          self,  Access.R,  0x00080000,  19,  signed=False)
            self.ENC2_B            =  self._ENC2_B(          self,  Access.R,  0x00100000,  20,  signed=False)
            self.ENC2_N            =  self._ENC2_N(          self,  Access.R,  0x00200000,  21,  signed=False)
            self.HALL_U            =  self._HALL_U(          self,  Access.R,  0x00400000,  22,  signed=False)
            self.HALL_V            =  self._HALL_V(          self,  Access.R,  0x00800000,  23,  signed=False)
            self.HALL_W            =  self._HALL_W(          self,  Access.R,  0x01000000,  24,  signed=False)
            self.REF_L             =  self._REF_L(           self,  Access.R,  0x02000000,  25,  signed=False)
            self.REF_R             =  self._REF_R(           self,  Access.R,  0x04000000,  26,  signed=False)
            self.REF_H             =  self._REF_H(           self,  Access.R,  0x08000000,  27,  signed=False)
            self.DIRECT_IN0        =  self._DIRECT_IN0(      self,  Access.R,  0x10000000,  28,  signed=False)
            self.DIRECT_IN1        =  self._DIRECT_IN1(      self,  Access.R,  0x20000000,  29,  signed=False)
            self.DIR_IN            =  self._DIR_IN(          self,  Access.R,  0x40000000,  30,  signed=False)
            self.PWM_IN            =  self._PWM_IN(          self,  Access.R,  0x80000000,  31,  signed=False)

    class _OUTPUTS_RAW(Register):

        class _PWM_UX1_L(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_UX1_L", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWM_UX1_H(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_UX1_H", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWM_VX2_L(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_VX2_L", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWM_VX2_H(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_VX2_H", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWM_WY1_L(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_WY1_L", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWM_WY1_H(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_WY1_H", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INT_OUT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INT_OUT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _FAULTN_OUT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FAULTN_OUT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWRUP_STATE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWRUP_STATE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DIFF_IN_FAIL_ENCA(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DIFF_IN_FAIL_ENCA", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DIFF_IN_FAIL_ENCB(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DIFF_IN_FAIL_ENCB", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DIFF_IN_FAIL_ENCN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DIFF_IN_FAIL_ENCN", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("OUTPUTS_RAW", parent, access, address, signed)
            self.PWM_UX1_L          =  self._PWM_UX1_L(        self,  Access.R,  0x00000001,  0,   signed=False)
            self.PWM_UX1_H          =  self._PWM_UX1_H(        self,  Access.R,  0x00000002,  1,   signed=False)
            self.PWM_VX2_L          =  self._PWM_VX2_L(        self,  Access.R,  0x00000004,  2,   signed=False)
            self.PWM_VX2_H          =  self._PWM_VX2_H(        self,  Access.R,  0x00000008,  3,   signed=False)
            self.PWM_WY1_L          =  self._PWM_WY1_L(        self,  Access.R,  0x00000010,  4,   signed=False)
            self.PWM_WY1_H          =  self._PWM_WY1_H(        self,  Access.R,  0x00000020,  5,   signed=False)
            self.INT_OUT            =  self._INT_OUT(          self,  Access.R,  0x00000040,  6,   signed=False)
            self.FAULTN_OUT         =  self._FAULTN_OUT(       self,  Access.R,  0x00000080,  7,   signed=False)
            self.PWRUP_STATE        =  self._PWRUP_STATE(      self,  Access.R,  0x001F0000,  16,  signed=False)
            self.DIFF_IN_FAIL_ENCA  =  self._DIFF_IN_FAIL_ENCA(self,  Access.R,  0x01000000,  24,  signed=False)
            self.DIFF_IN_FAIL_ENCB  =  self._DIFF_IN_FAIL_ENCB(self,  Access.R,  0x02000000,  25,  signed=False)
            self.DIFF_IN_FAIL_ENCN  =  self._DIFF_IN_FAIL_ENCN(self,  Access.R,  0x04000000,  26,  signed=False)

    class _IO_MATRIX(Register):

        class _PIN_ENC_A(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ENC_A        =  Option(0,  parent,  "ENC_A")
                    self.AINN_U       =  Option(1,  parent,  "AINN_U")
                    self.HALL_U       =  Option(2,  parent,  "HALL_U")
                    self.DIRECT_OUT0  =  Option(3,  parent,  "DIRECT_OUT0")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_A", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_ENC_B(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ENC_B       =  Option(0,  parent,  "ENC_B")
                    self.AINN_V      =  Option(1,  parent,  "AINN_V")
                    self.HALL_V      =  Option(2,  parent,  "HALL_V")
                    self.DIRECT_IN0  =  Option(3,  parent,  "DIRECT_IN0")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_B", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_ENC_N(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ENC_N            =  Option(0,  parent,  "ENC_N")
                    self.AINN_W           =  Option(1,  parent,  "AINN_W")
                    self.HALL_W           =  Option(2,  parent,  "HALL_W")
                    self.DIRECT_IN1_OUT1  =  Option(3,  parent,  "DIRECT_IN1_OUT1")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_N", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_HALL_U(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.HALL_U                  =  Option(0,  parent,  "HALL_U")
                    self.AINP_U                  =  Option(1,  parent,  "AINP_U")
                    self.ENC2_A                  =  Option(2,  parent,  "ENC2_A")
                    self.SDA                     =  Option(3,  parent,  "SDA")
                    self.DIG_DIFF_ENC_A_MONITOR  =  Option(6,  parent,  "DIG_DIFF_ENC_A_MONITOR")
                    self.DIG_DIFF_ENC_A_N        =  Option(7,  parent,  "DIG_DIFF_ENC_A_N")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_U", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_HALL_V(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.HALL_V                  =  Option(0,  parent,  "HALL_V")
                    self.AINP_V                  =  Option(1,  parent,  "AINP_V")
                    self.ENC2_B                  =  Option(2,  parent,  "ENC2_B")
                    self.SCL                     =  Option(3,  parent,  "SCL")
                    self.BRAKE                   =  Option(4,  parent,  "BRAKE")
                    self.SCL_OD                  =  Option(5,  parent,  "SCL_OD")
                    self.DIG_DIFF_ENC_B_MONITOR  =  Option(6,  parent,  "DIG_DIFF_ENC_B_MONITOR")
                    self.DIG_DIFF_ENC_B_N        =  Option(7,  parent,  "DIG_DIFF_ENC_B_N")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_V", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_HALL_W(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.HALL_W                  =  Option(0,  parent,  "HALL_W")
                    self.AINP_W                  =  Option(1,  parent,  "AINP_W")
                    self.ENC2_N                  =  Option(2,  parent,  "ENC2_N")
                    self.DIRECT_OUT2             =  Option(3,  parent,  "DIRECT_OUT2")
                    self.REF_H                   =  Option(4,  parent,  "REF_H")
                    self.DIG_DIFF_ENC_N_MONITOR  =  Option(6,  parent,  "DIG_DIFF_ENC_N_MONITOR")
                    self.DIG_DIFF_ENC_N_N        =  Option(7,  parent,  "DIG_DIFF_ENC_N_N")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_W", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_REF_L(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.REF_L       =  Option(0,  parent,  "REF_L")
                    self.REF_H       =  Option(1,  parent,  "REF_H")
                    self.DIRECT_IN0  =  Option(3,  parent,  "DIRECT_IN0")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_REF_L", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_REF_R(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.REF_L        =  Option(0,  parent,  "REF_L")
                    self.REF_H        =  Option(1,  parent,  "REF_H")
                    self.BRAKE        =  Option(2,  parent,  "BRAKE")
                    self.DIRECT_OUT1  =  Option(3,  parent,  "DIRECT_OUT1")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_REF_R", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_SDI(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.SDI         =  Option(0,  parent,  "SDI")
                    self.DIR_IN      =  Option(1,  parent,  "DIR_IN")
                    self.DIRECT_IN0  =  Option(3,  parent,  "DIRECT_IN0")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SDI", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_SDO(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.SDO          =  Option(0,  parent,  "SDO")
                    self.BRAKE        =  Option(1,  parent,  "BRAKE")
                    self.DIRECT_OUT0  =  Option(3,  parent,  "DIRECT_OUT0")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SDO", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_SCK(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.SCK         =  Option(0,  parent,  "SCK")
                    self.DIRECT_IN1  =  Option(1,  parent,  "DIRECT_IN1")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SCK", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_PWM_IN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.PWM_IN      =  Option(0,  parent,  "PWM_IN")
                    self.AIN         =  Option(1,  parent,  "AIN")
                    self.DIRECT_IN1  =  Option(3,  parent,  "DIRECT_IN1")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_PWM_IN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_UART_RXD(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.UART_RXD    =  Option(0,  parent,  "UART_RXD")
                    self.DIR_IN      =  Option(1,  parent,  "DIR_IN")
                    self.DIRECT_IN0  =  Option(3,  parent,  "DIRECT_IN0")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_UART_RXD", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_UART_TXD(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.UART_TXD     =  Option(0,  parent,  "UART_TXD")
                    self.BRAKE        =  Option(1,  parent,  "BRAKE")
                    self.DIRECT_OUT0  =  Option(2,  parent,  "DIRECT_OUT0")
                    self.DIRECT_OUT1  =  Option(3,  parent,  "DIRECT_OUT1")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_UART_TXD", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_FAULTN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.FAULTN_OD  =  Option(0,  parent,  "FAULTN_OD")
                    self.INT_OD     =  Option(1,  parent,  "INT_OD")
                    self.FAULTN_PP  =  Option(2,  parent,  "FAULTN_PP")
                    self.INT_PP     =  Option(3,  parent,  "INT_PP")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_FAULTN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        def __init__(self, parent, access, address, signed):
            super().__init__("IO_MATRIX", parent, access, address, signed)
            self.PIN_ENC_A     =  self._PIN_ENC_A(   self,  Access.RW,  0x00000003,  0,   signed=False)
            self.PIN_ENC_B     =  self._PIN_ENC_B(   self,  Access.RW,  0x0000000C,  2,   signed=False)
            self.PIN_ENC_N     =  self._PIN_ENC_N(   self,  Access.RW,  0x00000030,  4,   signed=False)
            self.PIN_HALL_U    =  self._PIN_HALL_U(  self,  Access.RW,  0x000001C0,  6,   signed=False)
            self.PIN_HALL_V    =  self._PIN_HALL_V(  self,  Access.RW,  0x00000E00,  9,   signed=False)
            self.PIN_HALL_W    =  self._PIN_HALL_W(  self,  Access.RW,  0x00007000,  12,  signed=False)
            self.PIN_REF_L     =  self._PIN_REF_L(   self,  Access.RW,  0x00018000,  15,  signed=False)
            self.PIN_REF_R     =  self._PIN_REF_R(   self,  Access.RW,  0x00060000,  17,  signed=False)
            self.PIN_SDI       =  self._PIN_SDI(     self,  Access.RW,  0x00180000,  19,  signed=False)
            self.PIN_SDO       =  self._PIN_SDO(     self,  Access.RW,  0x00600000,  21,  signed=False)
            self.PIN_SCK       =  self._PIN_SCK(     self,  Access.RW,  0x00800000,  23,  signed=False)
            self.PIN_PWM_IN    =  self._PIN_PWM_IN(  self,  Access.RW,  0x03000000,  24,  signed=False)
            self.PIN_UART_RXD  =  self._PIN_UART_RXD(self,  Access.RW,  0x0C000000,  26,  signed=False)
            self.PIN_UART_TXD  =  self._PIN_UART_TXD(self,  Access.RW,  0x30000000,  28,  signed=False)
            self.PIN_FAULTN    =  self._PIN_FAULTN(  self,  Access.RW,  0xC0000000,  30,  signed=False)

    class _IO_PU_PD(Register):

        class _PIN_ENC_A_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_A_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_ENC_B_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_B_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_ENC_N_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_N_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_HALL_U_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_U_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_HALL_V_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_V_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_HALL_W_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_W_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_REF_L_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_REF_L_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_REF_R_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_REF_R_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_ENC_A_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_A_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_ENC_B_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_B_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_ENC_N_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_ENC_N_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_HALL_U_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_U_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_HALL_V_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_V_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_HALL_W_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_HALL_W_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_REF_L_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_REF_L_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_REF_R_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_REF_R_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_SDI_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SDI_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_SCK_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SCK_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_PWM_IN_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_PWM_IN_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_UART_RXD_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_UART_RXD_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_SDO_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SDO_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_UART_TXD_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_UART_TXD_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_FAULTN_PU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_FAULTN_PU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_SDI_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SDI_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_SCK_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SCK_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_PWM_IN_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_PWM_IN_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_UART_RXD_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_UART_RXD_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_SDO_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_SDO_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_UART_TXD_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_UART_TXD_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_FAULTN_PD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_FAULTN_PD", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("IO_PU_PD", parent, access, address, signed)
            self.PIN_ENC_A_PU     =  self._PIN_ENC_A_PU(   self,  Access.RW,  0x00000001,  0,   signed=False)
            self.PIN_ENC_B_PU     =  self._PIN_ENC_B_PU(   self,  Access.RW,  0x00000002,  1,   signed=False)
            self.PIN_ENC_N_PU     =  self._PIN_ENC_N_PU(   self,  Access.RW,  0x00000004,  2,   signed=False)
            self.PIN_HALL_U_PU    =  self._PIN_HALL_U_PU(  self,  Access.RW,  0x00000008,  3,   signed=False)
            self.PIN_HALL_V_PU    =  self._PIN_HALL_V_PU(  self,  Access.RW,  0x00000010,  4,   signed=False)
            self.PIN_HALL_W_PU    =  self._PIN_HALL_W_PU(  self,  Access.RW,  0x00000020,  5,   signed=False)
            self.PIN_REF_L_PU     =  self._PIN_REF_L_PU(   self,  Access.RW,  0x00000040,  6,   signed=False)
            self.PIN_REF_R_PU     =  self._PIN_REF_R_PU(   self,  Access.RW,  0x00000080,  7,   signed=False)
            self.PIN_ENC_A_PD     =  self._PIN_ENC_A_PD(   self,  Access.RW,  0x00000100,  8,   signed=False)
            self.PIN_ENC_B_PD     =  self._PIN_ENC_B_PD(   self,  Access.RW,  0x00000200,  9,   signed=False)
            self.PIN_ENC_N_PD     =  self._PIN_ENC_N_PD(   self,  Access.RW,  0x00000400,  10,  signed=False)
            self.PIN_HALL_U_PD    =  self._PIN_HALL_U_PD(  self,  Access.RW,  0x00000800,  11,  signed=False)
            self.PIN_HALL_V_PD    =  self._PIN_HALL_V_PD(  self,  Access.RW,  0x00001000,  12,  signed=False)
            self.PIN_HALL_W_PD    =  self._PIN_HALL_W_PD(  self,  Access.RW,  0x00002000,  13,  signed=False)
            self.PIN_REF_L_PD     =  self._PIN_REF_L_PD(   self,  Access.RW,  0x00004000,  14,  signed=False)
            self.PIN_REF_R_PD     =  self._PIN_REF_R_PD(   self,  Access.RW,  0x00008000,  15,  signed=False)
            self.PIN_SDI_PU       =  self._PIN_SDI_PU(     self,  Access.RW,  0x00010000,  16,  signed=False)
            self.PIN_SCK_PU       =  self._PIN_SCK_PU(     self,  Access.RW,  0x00020000,  17,  signed=False)
            self.PIN_PWM_IN_PU    =  self._PIN_PWM_IN_PU(  self,  Access.RW,  0x00040000,  18,  signed=False)
            self.PIN_UART_RXD_PU  =  self._PIN_UART_RXD_PU(self,  Access.RW,  0x00080000,  19,  signed=False)
            self.PIN_SDO_PU       =  self._PIN_SDO_PU(     self,  Access.RW,  0x00100000,  20,  signed=False)
            self.PIN_UART_TXD_PU  =  self._PIN_UART_TXD_PU(self,  Access.RW,  0x00200000,  21,  signed=False)
            self.PIN_FAULTN_PU    =  self._PIN_FAULTN_PU(  self,  Access.RW,  0x00400000,  22,  signed=False)
            self.PIN_SDI_PD       =  self._PIN_SDI_PD(     self,  Access.RW,  0x01000000,  24,  signed=False)
            self.PIN_SCK_PD       =  self._PIN_SCK_PD(     self,  Access.RW,  0x02000000,  25,  signed=False)
            self.PIN_PWM_IN_PD    =  self._PIN_PWM_IN_PD(  self,  Access.RW,  0x04000000,  26,  signed=False)
            self.PIN_UART_RXD_PD  =  self._PIN_UART_RXD_PD(self,  Access.RW,  0x08000000,  27,  signed=False)
            self.PIN_SDO_PD       =  self._PIN_SDO_PD(     self,  Access.RW,  0x10000000,  28,  signed=False)
            self.PIN_UART_TXD_PD  =  self._PIN_UART_TXD_PD(self,  Access.RW,  0x20000000,  29,  signed=False)
            self.PIN_FAULTN_PD    =  self._PIN_FAULTN_PD(  self,  Access.RW,  0x40000000,  30,  signed=False)

    class _IO_CONFIG(Register):

        class _INV_PIN_ENC_A(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_ENC_A", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_ENC_B(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_ENC_B", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_ENC_N(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_ENC_N", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_HALL_U(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_HALL_U", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_HALL_V(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_HALL_V", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_HALL_W(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_HALL_W", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_REF_L(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_REF_L", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_REF_R(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_REF_R", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_SDI(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_SDI", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_SCK(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_SCK", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_PWM_IN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_PWM_IN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _INV_PIN_RXD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_PIN_RXD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENC_FLT(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NO_FLT    =  Option(0,  parent,  "NO_FLT")
                    self.FLT_1M    =  Option(1,  parent,  "FLT_1M")
                    self.FLT_500K  =  Option(2,  parent,  "FLT_500K")
                    self.FLT_100K  =  Option(3,  parent,  "FLT_100K")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENC_FLT", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _HALL_FLT(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NO_FLT    =  Option(0,  parent,  "NO_FLT")
                    self.FLT_1M    =  Option(1,  parent,  "FLT_1M")
                    self.FLT_500K  =  Option(2,  parent,  "FLT_500K")
                    self.FLT_100K  =  Option(3,  parent,  "FLT_100K")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_FLT", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _REF_FLT(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NO_FLT    =  Option(0,  parent,  "NO_FLT")
                    self.FLT_1M    =  Option(1,  parent,  "FLT_1M")
                    self.FLT_500K  =  Option(2,  parent,  "FLT_500K")
                    self.FLT_100K  =  Option(3,  parent,  "FLT_100K")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REF_FLT", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PWM_IN_FLT(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NO_FLT    =  Option(0,  parent,  "NO_FLT")
                    self.FLT_1M    =  Option(1,  parent,  "FLT_1M")
                    self.FLT_500K  =  Option(2,  parent,  "FLT_500K")
                    self.FLT_100K  =  Option(3,  parent,  "FLT_100K")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_IN_FLT", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _ANA_DIV_VCCIO(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.DIV_BY_4P5  =  Option(0,  parent,  "DIV_BY_4P5")
                    self.DIV_BY_3P0  =  Option(1,  parent,  "DIV_BY_3P0")
                    self.DIV_BY_2P2  =  Option(2,  parent,  "DIV_BY_2P2")
                    self.DIV_BY_1P0  =  Option(3,  parent,  "DIV_BY_1P0")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ANA_DIV_VCCIO", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _ANA_DIV_VCCIOF(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.DIV_BY_4P5  =  Option(0,  parent,  "DIV_BY_4P5")
                    self.DIV_BY_3P0  =  Option(1,  parent,  "DIV_BY_3P0")
                    self.DIV_BY_2P2  =  Option(2,  parent,  "DIV_BY_2P2")
                    self.DIV_BY_1P0  =  Option(3,  parent,  "DIV_BY_1P0")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ANA_DIV_VCCIOF", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PIN_REF_L_ONLY(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_REF_L_ONLY", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIN_REF_R_ONLY(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIN_REF_R_ONLY", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DIFF_DELAY(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DIFF_DELAY", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("IO_CONFIG", parent, access, address, signed)
            self.INV_PIN_ENC_A   =  self._INV_PIN_ENC_A( self,  Access.RW,  0x00000001,  0,   signed=False)
            self.INV_PIN_ENC_B   =  self._INV_PIN_ENC_B( self,  Access.RW,  0x00000002,  1,   signed=False)
            self.INV_PIN_ENC_N   =  self._INV_PIN_ENC_N( self,  Access.RW,  0x00000004,  2,   signed=False)
            self.INV_PIN_HALL_U  =  self._INV_PIN_HALL_U(self,  Access.RW,  0x00000008,  3,   signed=False)
            self.INV_PIN_HALL_V  =  self._INV_PIN_HALL_V(self,  Access.RW,  0x00000010,  4,   signed=False)
            self.INV_PIN_HALL_W  =  self._INV_PIN_HALL_W(self,  Access.RW,  0x00000020,  5,   signed=False)
            self.INV_PIN_REF_L   =  self._INV_PIN_REF_L( self,  Access.RW,  0x00000040,  6,   signed=False)
            self.INV_PIN_REF_R   =  self._INV_PIN_REF_R( self,  Access.RW,  0x00000080,  7,   signed=False)
            self.INV_PIN_SDI     =  self._INV_PIN_SDI(   self,  Access.RW,  0x00000100,  8,   signed=False)
            self.INV_PIN_SCK     =  self._INV_PIN_SCK(   self,  Access.RW,  0x00000200,  9,   signed=False)
            self.INV_PIN_PWM_IN  =  self._INV_PIN_PWM_IN(self,  Access.RW,  0x00000400,  10,  signed=False)
            self.INV_PIN_RXD     =  self._INV_PIN_RXD(   self,  Access.RW,  0x00000800,  11,  signed=False)
            self.ENC_FLT         =  self._ENC_FLT(       self,  Access.RW,  0x00003000,  12,  signed=False)
            self.HALL_FLT        =  self._HALL_FLT(      self,  Access.RW,  0x0000C000,  14,  signed=False)
            self.REF_FLT         =  self._REF_FLT(       self,  Access.RW,  0x00030000,  16,  signed=False)
            self.PWM_IN_FLT      =  self._PWM_IN_FLT(    self,  Access.RW,  0x000C0000,  18,  signed=False)
            self.ANA_DIV_VCCIO   =  self._ANA_DIV_VCCIO( self,  Access.RW,  0x00300000,  20,  signed=False)
            self.ANA_DIV_VCCIOF  =  self._ANA_DIV_VCCIOF(self,  Access.RW,  0x00C00000,  22,  signed=False)
            self.PIN_REF_L_ONLY  =  self._PIN_REF_L_ONLY(self,  Access.RW,  0x01000000,  24,  signed=False)
            self.PIN_REF_R_ONLY  =  self._PIN_REF_R_ONLY(self,  Access.RW,  0x02000000,  25,  signed=False)
            self.DIFF_DELAY      =  self._DIFF_DELAY(    self,  Access.RW,  0xF0000000,  28,  signed=False)

    class _STATUS_FLAGS(Register):

        class _PWRUP_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWRUP_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SPI_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SPI_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UART_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UART_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VCCIOF_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VCCIOF_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CP_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CP_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UV_VM_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UV_VM_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POWER_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POWER_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLK_PLL_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_PLL_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EXT_RES_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EXT_RES_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_LIMIT_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_LIMIT_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VEL_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VEL_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OT_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OT_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DIFF_ENC_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DIFF_ENC_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _IO_CONTROLLER_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IO_CONTROLLER_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_STALL_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_STALL_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_TARGET_REACHED_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_TARGET_REACHED_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_VEL_REACHED_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_VEL_REACHED_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_VZERO_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_VZERO_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_REF_LR_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_REF_LR_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_REF_H_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_REF_H_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ABN_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ABN_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CURRENT_OVERLOAD_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CURRENT_OVERLOAD_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I_CLIPPED_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I_CLIPPED_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AIN_CLIPPED_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AIN_CLIPPED_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VM_TEMP_CLIPPED_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VM_TEMP_CLIPPED_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OV_VM_LIMIT_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OV_VM_LIMIT_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OVERTEMP_FAIL_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OVERTEMP_FAIL_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SYS_READY_STATE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SYS_READY_STATE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _GDRV_ON_STATE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("GDRV_ON_STATE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("STATUS_FLAGS", parent, access, address, signed)
            self.PWRUP_FAIL_STATUS           =  self._PWRUP_FAIL_STATUS(         self,  Access.R,  0x00000001,  0,   signed=False)
            self.SPI_FAIL_STATUS             =  self._SPI_FAIL_STATUS(           self,  Access.R,  0x00000002,  1,   signed=False)
            self.UART_FAIL_STATUS            =  self._UART_FAIL_STATUS(          self,  Access.R,  0x00000004,  2,   signed=False)
            self.VCCIOF_FAIL_STATUS          =  self._VCCIOF_FAIL_STATUS(        self,  Access.R,  0x00000008,  3,   signed=False)
            self.CP_FAIL_STATUS              =  self._CP_FAIL_STATUS(            self,  Access.R,  0x00000010,  4,   signed=False)
            self.UV_VM_STATUS                =  self._UV_VM_STATUS(              self,  Access.R,  0x00000020,  5,   signed=False)
            self.POWER_FAIL_STATUS           =  self._POWER_FAIL_STATUS(         self,  Access.R,  0x00000040,  6,   signed=False)
            self.CLK_PLL_FAIL_STATUS         =  self._CLK_PLL_FAIL_STATUS(       self,  Access.R,  0x00000080,  7,   signed=False)
            self.EXT_RES_FAIL_STATUS         =  self._EXT_RES_FAIL_STATUS(       self,  Access.R,  0x00000100,  8,   signed=False)
            self.ADC_FAIL_STATUS             =  self._ADC_FAIL_STATUS(           self,  Access.R,  0x00000200,  9,   signed=False)
            self.TEMP_LIMIT_FAIL_STATUS      =  self._TEMP_LIMIT_FAIL_STATUS(    self,  Access.R,  0x00000400,  10,  signed=False)
            self.VEL_FAIL_STATUS             =  self._VEL_FAIL_STATUS(           self,  Access.R,  0x00000800,  11,  signed=False)
            self.SHRT_FAIL_STATUS            =  self._SHRT_FAIL_STATUS(          self,  Access.R,  0x00001000,  12,  signed=False)
            self.OT_FAIL_STATUS              =  self._OT_FAIL_STATUS(            self,  Access.R,  0x00002000,  13,  signed=False)
            self.DIFF_ENC_FAIL_STATUS        =  self._DIFF_ENC_FAIL_STATUS(      self,  Access.R,  0x00004000,  14,  signed=False)
            self.IO_CONTROLLER_STATUS        =  self._IO_CONTROLLER_STATUS(      self,  Access.R,  0x00008000,  15,  signed=False)
            self.RAMP_STALL_FAIL_STATUS      =  self._RAMP_STALL_FAIL_STATUS(    self,  Access.R,  0x00010000,  16,  signed=False)
            self.RAMP_TARGET_REACHED_STATUS  =  self._RAMP_TARGET_REACHED_STATUS(self,  Access.R,  0x00020000,  17,  signed=False)
            self.RAMP_VEL_REACHED_STATUS     =  self._RAMP_VEL_REACHED_STATUS(   self,  Access.R,  0x00040000,  18,  signed=False)
            self.RAMP_VZERO_STATUS           =  self._RAMP_VZERO_STATUS(         self,  Access.R,  0x00080000,  19,  signed=False)
            self.RAMP_REF_LR_STATUS          =  self._RAMP_REF_LR_STATUS(        self,  Access.R,  0x00100000,  20,  signed=False)
            self.RAMP_REF_H_STATUS           =  self._RAMP_REF_H_STATUS(         self,  Access.R,  0x00200000,  21,  signed=False)
            self.ABN_FAIL_STATUS             =  self._ABN_FAIL_STATUS(           self,  Access.R,  0x00400000,  22,  signed=False)
            self.HALL_FAIL_STATUS            =  self._HALL_FAIL_STATUS(          self,  Access.R,  0x00800000,  23,  signed=False)
            self.CURRENT_OVERLOAD_STATUS     =  self._CURRENT_OVERLOAD_STATUS(   self,  Access.R,  0x01000000,  24,  signed=False)
            self.I_CLIPPED_STATUS            =  self._I_CLIPPED_STATUS(          self,  Access.R,  0x02000000,  25,  signed=False)
            self.AIN_CLIPPED_STATUS          =  self._AIN_CLIPPED_STATUS(        self,  Access.R,  0x04000000,  26,  signed=False)
            self.VM_TEMP_CLIPPED_STATUS      =  self._VM_TEMP_CLIPPED_STATUS(    self,  Access.R,  0x08000000,  27,  signed=False)
            self.OV_VM_LIMIT_FAIL_STATUS     =  self._OV_VM_LIMIT_FAIL_STATUS(   self,  Access.R,  0x10000000,  28,  signed=False)
            self.OVERTEMP_FAIL_STATUS        =  self._OVERTEMP_FAIL_STATUS(      self,  Access.R,  0x20000000,  29,  signed=False)
            self.SYS_READY_STATE             =  self._SYS_READY_STATE(           self,  Access.R,  0x40000000,  30,  signed=False)
            self.GDRV_ON_STATE               =  self._GDRV_ON_STATE(             self,  Access.R,  0x80000000,  31,  signed=False)

    class _EVENTS(Register):

        class _RST_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RST_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SPI_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SPI_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UART_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UART_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VCCIOF_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VCCIOF_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CP_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CP_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UV_VM_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UV_VM_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POWER_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POWER_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLK_PLL_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_PLL_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EXT_RES_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EXT_RES_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_LIMIT_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_LIMIT_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VEL_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VEL_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OT_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OT_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DIFF_ENC_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DIFF_ENC_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _IO_CONTROLLER_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IO_CONTROLLER_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_STALL_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_STALL_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_TARGET_REACHED_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_TARGET_REACHED_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_VEL_REACHED_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_VEL_REACHED_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_VZERO_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_VZERO_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_REF_LR_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_REF_LR_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_REF_H_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_REF_H_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ABN_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ABN_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CURRENT_OVERLOAD_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CURRENT_OVERLOAD_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I_CLIPPED_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I_CLIPPED_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AIN_CLIPPED_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AIN_CLIPPED_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VM_TEMP_CLIPPED_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VM_TEMP_CLIPPED_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OV_VM_LIMIT_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OV_VM_LIMIT_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OVERTEMP_FAIL_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OVERTEMP_FAIL_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SYS_READY_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SYS_READY_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _GDRV_ON_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("GDRV_ON_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("EVENTS", parent, access, address, signed)
            self.RST_EVENT                  =  self._RST_EVENT(                self,  Access.RWC,  0x00000001,  0,   signed=False)
            self.SPI_FAIL_EVENT             =  self._SPI_FAIL_EVENT(           self,  Access.RWC,  0x00000002,  1,   signed=False)
            self.UART_FAIL_EVENT            =  self._UART_FAIL_EVENT(          self,  Access.RWC,  0x00000004,  2,   signed=False)
            self.VCCIOF_FAIL_EVENT          =  self._VCCIOF_FAIL_EVENT(        self,  Access.RWC,  0x00000008,  3,   signed=False)
            self.CP_FAIL_EVENT              =  self._CP_FAIL_EVENT(            self,  Access.RWC,  0x00000010,  4,   signed=False)
            self.UV_VM_EVENT                =  self._UV_VM_EVENT(              self,  Access.RWC,  0x00000020,  5,   signed=False)
            self.POWER_FAIL_EVENT           =  self._POWER_FAIL_EVENT(         self,  Access.RWC,  0x00000040,  6,   signed=False)
            self.CLK_PLL_FAIL_EVENT         =  self._CLK_PLL_FAIL_EVENT(       self,  Access.RWC,  0x00000080,  7,   signed=False)
            self.EXT_RES_FAIL_EVENT         =  self._EXT_RES_FAIL_EVENT(       self,  Access.RWC,  0x00000100,  8,   signed=False)
            self.ADC_FAIL_EVENT             =  self._ADC_FAIL_EVENT(           self,  Access.RWC,  0x00000200,  9,   signed=False)
            self.TEMP_LIMIT_FAIL_EVENT      =  self._TEMP_LIMIT_FAIL_EVENT(    self,  Access.RWC,  0x00000400,  10,  signed=False)
            self.VEL_FAIL_EVENT             =  self._VEL_FAIL_EVENT(           self,  Access.RWC,  0x00000800,  11,  signed=False)
            self.SHRT_FAIL_EVENT            =  self._SHRT_FAIL_EVENT(          self,  Access.RWC,  0x00001000,  12,  signed=False)
            self.OT_FAIL_EVENT              =  self._OT_FAIL_EVENT(            self,  Access.RWC,  0x00002000,  13,  signed=False)
            self.DIFF_ENC_FAIL_EVENT        =  self._DIFF_ENC_FAIL_EVENT(      self,  Access.RWC,  0x00004000,  14,  signed=False)
            self.IO_CONTROLLER_EVENT        =  self._IO_CONTROLLER_EVENT(      self,  Access.RWC,  0x00008000,  15,  signed=False)
            self.RAMP_STALL_FAIL_EVENT      =  self._RAMP_STALL_FAIL_EVENT(    self,  Access.RWC,  0x00010000,  16,  signed=False)
            self.RAMP_TARGET_REACHED_EVENT  =  self._RAMP_TARGET_REACHED_EVENT(self,  Access.RWC,  0x00020000,  17,  signed=False)
            self.RAMP_VEL_REACHED_EVENT     =  self._RAMP_VEL_REACHED_EVENT(   self,  Access.RWC,  0x00040000,  18,  signed=False)
            self.RAMP_VZERO_EVENT           =  self._RAMP_VZERO_EVENT(         self,  Access.RWC,  0x00080000,  19,  signed=False)
            self.RAMP_REF_LR_EVENT          =  self._RAMP_REF_LR_EVENT(        self,  Access.RWC,  0x00100000,  20,  signed=False)
            self.RAMP_REF_H_EVENT           =  self._RAMP_REF_H_EVENT(         self,  Access.RWC,  0x00200000,  21,  signed=False)
            self.ABN_FAIL_EVENT             =  self._ABN_FAIL_EVENT(           self,  Access.RWC,  0x00400000,  22,  signed=False)
            self.HALL_FAIL_EVENT            =  self._HALL_FAIL_EVENT(          self,  Access.RWC,  0x00800000,  23,  signed=False)
            self.CURRENT_OVERLOAD_EVENT     =  self._CURRENT_OVERLOAD_EVENT(   self,  Access.RWC,  0x01000000,  24,  signed=False)
            self.I_CLIPPED_EVENT            =  self._I_CLIPPED_EVENT(          self,  Access.RWC,  0x02000000,  25,  signed=False)
            self.AIN_CLIPPED_EVENT          =  self._AIN_CLIPPED_EVENT(        self,  Access.RWC,  0x04000000,  26,  signed=False)
            self.VM_TEMP_CLIPPED_EVENT      =  self._VM_TEMP_CLIPPED_EVENT(    self,  Access.RWC,  0x08000000,  27,  signed=False)
            self.OV_VM_LIMIT_FAIL_EVENT     =  self._OV_VM_LIMIT_FAIL_EVENT(   self,  Access.RWC,  0x10000000,  28,  signed=False)
            self.OVERTEMP_FAIL_EVENT        =  self._OVERTEMP_FAIL_EVENT(      self,  Access.RWC,  0x20000000,  29,  signed=False)
            self.SYS_READY_EVENT            =  self._SYS_READY_EVENT(          self,  Access.RWC,  0x40000000,  30,  signed=False)
            self.GDRV_ON_EVENT              =  self._GDRV_ON_EVENT(            self,  Access.RWC,  0x80000000,  31,  signed=False)

    class _FAULTN_INT_MASK(Register):

        class _FAULTN_INT_MASK(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FAULTN_INT_MASK", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("FAULTN_INT_MASK", parent, access, address, signed)
            self.FAULTN_INT_MASK  =  self._FAULTN_INT_MASK(self,  Access.RW,  0xFFFFFFFF,  0,  signed=False)

    class _SPI_STATUS_MASK(Register):

        class _SPI_STATUS_MASK(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SPI_STATUS_MASK", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("SPI_STATUS_MASK", parent, access, address, signed)
            self.SPI_STATUS_MASK  =  self._SPI_STATUS_MASK(self,  Access.RW,  0xFFFFFFFF,  0,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("CHIP", channel, block, width)
        self.ID               =  self._ID(             self,  Access.R,    0x0000,  False)
        self.VARIANT          =  self._VARIANT(        self,  Access.R,    0x0001,  False)
        self.REVISION         =  self._REVISION(       self,  Access.R,    0x0002,  False)
        self.DATE             =  self._DATE(           self,  Access.R,    0x0003,  False)
        self.INPUTS_RAW       =  self._INPUTS_RAW(     self,  Access.R,    0x0004,  False)
        self.OUTPUTS_RAW      =  self._OUTPUTS_RAW(    self,  Access.R,    0x0005,  False)
        self.IO_MATRIX        =  self._IO_MATRIX(      self,  Access.RW,   0x0006,  False)
        self.IO_PU_PD         =  self._IO_PU_PD(       self,  Access.RW,   0x0007,  False)
        self.IO_CONFIG        =  self._IO_CONFIG(      self,  Access.RW,   0x0008,  False)
        self.STATUS_FLAGS     =  self._STATUS_FLAGS(   self,  Access.R,    0x0009,  False)
        self.EVENTS           =  self._EVENTS(         self,  Access.RWC,  0x000A,  False)
        self.FAULTN_INT_MASK  =  self._FAULTN_INT_MASK(self,  Access.RW,   0x000B,  False)
        self.SPI_STATUS_MASK  =  self._SPI_STATUS_MASK(self,  Access.RW,   0x000C,  False)

class _CLK_CTRL(RegisterGroup):

    class _CONFIG(Register):

        class _COMMIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COMMIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PLL_IN_CLK(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.INT_CLK  =  Option(0,  parent,  "INT_CLK")
                    self.EXT_CLK  =  Option(1,  parent,  "EXT_CLK")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PLL_IN_CLK", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PLL_EN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.INT_OSC  =  Option(0,  parent,  "INT_OSC")
                    self.PLL      =  Option(1,  parent,  "PLL")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PLL_EN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _ADC_CLK_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CLK_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWM_CLK_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_CLK_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLK_FSM_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_FSM_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLOCK_DIVIDER(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLOCK_DIVIDER", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("CONFIG", parent, access, address, signed)
            self.COMMIT         =  self._COMMIT(       self,  Access.RW,  0x00000001,  0,  signed=False)
            self.PLL_IN_CLK     =  self._PLL_IN_CLK(   self,  Access.RW,  0x00000002,  1,  signed=False)
            self.PLL_EN         =  self._PLL_EN(       self,  Access.RW,  0x00000004,  2,  signed=False)
            self.ADC_CLK_EN     =  self._ADC_CLK_EN(   self,  Access.RW,  0x00000008,  3,  signed=False)
            self.PWM_CLK_EN     =  self._PWM_CLK_EN(   self,  Access.RW,  0x00000010,  4,  signed=False)
            self.CLK_FSM_EN     =  self._CLK_FSM_EN(   self,  Access.RW,  0x00000020,  5,  signed=False)
            self.CLOCK_DIVIDER  =  self._CLOCK_DIVIDER(self,  Access.RW,  0x00001F00,  8,  signed=False)

    class _STATUS(Register):

        class _CLK_1M0_OK(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_1M0_OK", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLK_1M0_TMO(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_1M0_TMO", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLK_FSM_ERR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_FSM_ERR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLK_ISSTUCK(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_ISSTUCK", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PLL_ERR_SYN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PLL_ERR_SYN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PLL_LOCK_ON(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PLL_LOCK_ON", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PLL_READY(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PLL_READY", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLK_FSM_ERR_RPT(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NO_ERR_RPT   =  Option(0,    parent,  "NO_ERR_RPT")
                    self.NOT_USED     =  Option(1,    parent,  "NOT_USED")
                    self.DET_ERR_RPT  =  Option(2,    parent,  "DET_ERR_RPT")
                    self.STK_ERR_RPT  =  Option(4,    parent,  "STK_ERR_RPT")
                    self.PLL_ERR_RPT  =  Option(8,    parent,  "PLL_ERR_RPT")
                    self.UNK_ERR_RPT  =  Option(255,  parent,  "UNK_ERR_RPT")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_FSM_ERR_RPT", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _CLK_FSM_FLG(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_FSM_FLG", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("STATUS", parent, access, address, signed)
            self.CLK_1M0_OK       =  self._CLK_1M0_OK(     self,  Access.R,  0x00000001,  0,   signed=False)
            self.CLK_1M0_TMO      =  self._CLK_1M0_TMO(    self,  Access.R,  0x00000002,  1,   signed=False)
            self.CLK_FSM_ERR      =  self._CLK_FSM_ERR(    self,  Access.R,  0x00000004,  2,   signed=False)
            self.CLK_ISSTUCK      =  self._CLK_ISSTUCK(    self,  Access.R,  0x00000008,  3,   signed=False)
            self.PLL_ERR_SYN      =  self._PLL_ERR_SYN(    self,  Access.R,  0x00000010,  4,   signed=False)
            self.PLL_LOCK_ON      =  self._PLL_LOCK_ON(    self,  Access.R,  0x00000020,  5,   signed=False)
            self.PLL_READY        =  self._PLL_READY(      self,  Access.R,  0x00000040,  6,   signed=False)
            self.CLK_FSM_ERR_RPT  =  self._CLK_FSM_ERR_RPT(self,  Access.R,  0x00FF0000,  16,  signed=False)
            self.CLK_FSM_FLG      =  self._CLK_FSM_FLG(    self,  Access.R,  0xFF000000,  24,  signed=False)

    class _TEST_MODE_0(Register):

        class _OTP_CLK_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OTP_CLK_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PLL_DEL_SEL(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.DELAY_135US  =  Option(0,  parent,  "DELAY_135US")
                    self.DELAY_210US  =  Option(1,  parent,  "DELAY_210US")
                    self.DELAY_360US  =  Option(2,  parent,  "DELAY_360US")
                    self.DELAY_510US  =  Option(3,  parent,  "DELAY_510US")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PLL_DEL_SEL", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PLL_ERR_SEL(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.REAL_TIME  =  Option(0,  parent,  "REAL_TIME")
                    self.LATCHED    =  Option(1,  parent,  "LATCHED")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PLL_ERR_SEL", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PLL_DIV_REG(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PLL_DIV_REG", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TEST_MODE_0", parent, access, address, signed)
            self.OTP_CLK_EN   =  self._OTP_CLK_EN( self,  Access.RW,  0x00000001,  0,  signed=False)
            self.PLL_DEL_SEL  =  self._PLL_DEL_SEL(self,  Access.RW,  0x00000006,  1,  signed=False)
            self.PLL_ERR_SEL  =  self._PLL_ERR_SEL(self,  Access.RW,  0x00000008,  3,  signed=False)
            self.PLL_DIV_REG  =  self._PLL_DIV_REG(self,  Access.RW,  0x00007F00,  8,  signed=False)

    class _TEST_MODE_1(Register):

        class _TM_1M0_OK(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_1M0_OK", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_BLK_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_BLK_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_CLK_CFG(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_CLK_CFG", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_CLK_MUX(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_CLK_MUX", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_BLK_CFG(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_BLK_CFG", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_PLL_BUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_PLL_BUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_DMUX_SEL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_DMUX_SEL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_INT_MDE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_INT_MDE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_SYS_REQ(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_SYS_REQ", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_FLT_500(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_FLT_500", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_GTD_CFG(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_GTD_CFG", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_GTD_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_GTD_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_PLL_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_PLL_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_PLL_ERR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_PLL_ERR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_DIS_CKWD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_DIS_CKWD", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TEST_MODE_1", parent, access, address, signed)
            self.TM_1M0_OK    =  self._TM_1M0_OK(  self,  Access.RW,  0x00000001,  0,   signed=False)
            self.TM_BLK_EN    =  self._TM_BLK_EN(  self,  Access.RW,  0x00000002,  1,   signed=False)
            self.TM_CLK_CFG   =  self._TM_CLK_CFG( self,  Access.RW,  0x00000004,  2,   signed=False)
            self.TM_CLK_MUX   =  self._TM_CLK_MUX( self,  Access.RW,  0x00000008,  3,   signed=False)
            self.TM_BLK_CFG   =  self._TM_BLK_CFG( self,  Access.RW,  0x000000F0,  4,   signed=False)
            self.TM_PLL_BUS   =  self._TM_PLL_BUS( self,  Access.RW,  0x00001F00,  8,   signed=False)
            self.TM_DMUX_SEL  =  self._TM_DMUX_SEL(self,  Access.RW,  0x001F0000,  16,  signed=False)
            self.TM_INT_MDE   =  self._TM_INT_MDE( self,  Access.RW,  0x01000000,  24,  signed=False)
            self.TM_SYS_REQ   =  self._TM_SYS_REQ( self,  Access.RW,  0x02000000,  25,  signed=False)
            self.TM_FLT_500   =  self._TM_FLT_500( self,  Access.RW,  0x04000000,  26,  signed=False)
            self.TM_GTD_CFG   =  self._TM_GTD_CFG( self,  Access.RW,  0x08000000,  27,  signed=False)
            self.TM_GTD_EN    =  self._TM_GTD_EN(  self,  Access.RW,  0x10000000,  28,  signed=False)
            self.TM_PLL_FRC   =  self._TM_PLL_FRC( self,  Access.RW,  0x20000000,  29,  signed=False)
            self.TM_PLL_ERR   =  self._TM_PLL_ERR( self,  Access.RW,  0x40000000,  30,  signed=False)
            self.TM_DIS_CKWD  =  self._TM_DIS_CKWD(self,  Access.RW,  0x80000000,  31,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("CLK_CTRL", channel, block, width)
        self.CONFIG       =  self._CONFIG(     self,  Access.RW,  0x0040,  False)
        self.STATUS       =  self._STATUS(     self,  Access.R,   0x0041,  False)
        self.TEST_MODE_0  =  self._TEST_MODE_0(self,  Access.RW,  0x0042,  False)
        self.TEST_MODE_1  =  self._TEST_MODE_1(self,  Access.RW,  0x0043,  False)

class _ADC(RegisterGroup):

    class _CONFIG(Register):

        class _SELECT_ADC_0(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.INVALID  =  Option(0,  parent,  "INVALID")
                    self.ADC_0    =  Option(1,  parent,  "ADC_0")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SELECT_ADC_0", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _SELECT_ADC_1(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.INVALID  =  Option(0,  parent,  "INVALID")
                    self.ADC_1    =  Option(1,  parent,  "ADC_1")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SELECT_ADC_1", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _NRST_ADC_0(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.RESET   =  Option(0,  parent,  "RESET")
                    self.ENABLE  =  Option(1,  parent,  "ENABLE")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("NRST_ADC_0", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _NRST_ADC_1(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.RESET   =  Option(0,  parent,  "RESET")
                    self.ENABLE  =  Option(1,  parent,  "ENABLE")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("NRST_ADC_1", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _CSA_AZ_FLT_EXP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CSA_AZ_FLT_EXP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALF_WAKEUP_FREQ(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.TWO_MHZ  =  Option(0,  parent,  "TWO_MHZ")
                    self.ONE_MHZ  =  Option(1,  parent,  "ONE_MHZ")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALF_WAKEUP_FREQ", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _ADC0_CONFIG_DONE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ZERO  =  Option(0,  parent,  "ZERO")
                    self.ONE   =  Option(1,  parent,  "ONE")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC0_CONFIG_DONE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _ADC1_CONFIG_DONE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ZERO  =  Option(0,  parent,  "ZERO")
                    self.ONE   =  Option(1,  parent,  "ONE")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC1_CONFIG_DONE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _CSA_GEN_VALID_AFTER_2MEAS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CSA_GEN_VALID_AFTER_2MEAS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADAPT_CSA_MEAS_ORDER(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADAPT_CSA_MEAS_ORDER", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CSA_ONLY_2MEAS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CSA_ONLY_2MEAS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DISABLE_ADAPT_CSA_TRIGGER(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DISABLE_ADAPT_CSA_TRIGGER", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("CONFIG", parent, access, address, signed)
            self.SELECT_ADC_0               =  self._SELECT_ADC_0(             self,  Access.RW,  0x00000001,  0,   signed=False)
            self.SELECT_ADC_1               =  self._SELECT_ADC_1(             self,  Access.RW,  0x00000002,  1,   signed=False)
            self.NRST_ADC_0                 =  self._NRST_ADC_0(               self,  Access.RW,  0x00000004,  2,   signed=False)
            self.NRST_ADC_1                 =  self._NRST_ADC_1(               self,  Access.RW,  0x00000008,  3,   signed=False)
            self.CSA_AZ_FLT_EXP             =  self._CSA_AZ_FLT_EXP(           self,  Access.RW,  0x00000F00,  8,   signed=False)
            self.HALF_WAKEUP_FREQ           =  self._HALF_WAKEUP_FREQ(         self,  Access.RW,  0x00001000,  12,  signed=False)
            self.ADC0_CONFIG_DONE           =  self._ADC0_CONFIG_DONE(         self,  Access.RW,  0x00004000,  14,  signed=False)
            self.ADC1_CONFIG_DONE           =  self._ADC1_CONFIG_DONE(         self,  Access.RW,  0x00008000,  15,  signed=False)
            self.CSA_GEN_VALID_AFTER_2MEAS  =  self._CSA_GEN_VALID_AFTER_2MEAS(self,  Access.RW,  0x00010000,  16,  signed=False)
            self.ADAPT_CSA_MEAS_ORDER       =  self._ADAPT_CSA_MEAS_ORDER(     self,  Access.RW,  0x00020000,  17,  signed=False)
            self.CSA_ONLY_2MEAS             =  self._CSA_ONLY_2MEAS(           self,  Access.RW,  0x00040000,  18,  signed=False)
            self.DISABLE_ADAPT_CSA_TRIGGER  =  self._DISABLE_ADAPT_CSA_TRIGGER(self,  Access.RW,  0x00080000,  19,  signed=False)

    class _ADC_VERSION(Register):

        class _VERSION_NUMBER(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VERSION_NUMBER", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("ADC_VERSION", parent, access, address, signed)
            self.VERSION_NUMBER  =  self._VERSION_NUMBER(self,  Access.R,  0xFFFFFFFF,  0,  signed=False)

    class _I1_I0_RAW(Register):

        class _I0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("I1_I0_RAW", parent, access, address, signed)
            self.I0  =  self._I0(self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.I1  =  self._I1(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _VM_I2_RAW(Register):

        class _I2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VM", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VM_I2_RAW", parent, access, address, signed)
            self.I2  =  self._I2(self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.VM  =  self._VM(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _TEMP_RAW(Register):

        class _TEMP_EXT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_EXT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_INT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_INT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TEMP_RAW", parent, access, address, signed)
            self.TEMP_EXT  =  self._TEMP_EXT(self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.TEMP_INT  =  self._TEMP_INT(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _AINV_AINU_RAW(Register):

        class _AINU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AINU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AINV(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AINV", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("AINV_AINU_RAW", parent, access, address, signed)
            self.AINU  =  self._AINU(self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.AINV  =  self._AINV(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _AIN_AINW_RAW(Register):

        class _AINW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AINW", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AIN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AIN", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("AIN_AINW_RAW", parent, access, address, signed)
            self.AINW  =  self._AINW(self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.AIN   =  self._AIN( self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _SAMPLE_HOLD_TIMES(Register):

        class _SHIFT_SAMPLE_0(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NS_500  =  Option(0,  parent,  "NS_500")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHIFT_SAMPLE_0", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _SHIFT_SAMPLE_1(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NS_500  =  Option(0,  parent,  "NS_500")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHIFT_SAMPLE_1", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _HOLD_TIME_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HOLD_TIME_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HOLD_TIME_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HOLD_TIME_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("SAMPLE_HOLD_TIMES", parent, access, address, signed)
            self.SHIFT_SAMPLE_0  =  self._SHIFT_SAMPLE_0(self,  Access.RW,  0x000000FF,  0,   signed=False)
            self.SHIFT_SAMPLE_1  =  self._SHIFT_SAMPLE_1(self,  Access.RW,  0x0000FF00,  8,   signed=False)
            self.HOLD_TIME_0     =  self._HOLD_TIME_0(   self,  Access.RW,  0x00FF0000,  16,  signed=False)
            self.HOLD_TIME_1     =  self._HOLD_TIME_1(   self,  Access.RW,  0xFF000000,  24,  signed=False)

    class _RW_ADDR_DATA(Register):

        class _REG_ADDR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REG_ADDR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _REG_DATA_WR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REG_DATA_WR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RD_STROBE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NO_ACTION  =  Option(0,  parent,  "NO_ACTION")
                    self.READ       =  Option(1,  parent,  "READ")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RD_STROBE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _WR_STROBE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NO_ACTION  =  Option(0,  parent,  "NO_ACTION")
                    self.WRITE      =  Option(1,  parent,  "WRITE")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("WR_STROBE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _RD_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RD_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _WR_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("WR_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RW_ADDR_DATA", parent, access, address, signed)
            self.REG_ADDR     =  self._REG_ADDR(   self,  Access.RW,  0x0000003F,  0,   signed=False)
            self.REG_DATA_WR  =  self._REG_DATA_WR(self,  Access.RW,  0x0000FF00,  8,   signed=False)
            self.RD_STROBE    =  self._RD_STROBE(  self,  Access.RW,  0x00010000,  16,  signed=False)
            self.WR_STROBE    =  self._WR_STROBE(  self,  Access.RW,  0x00020000,  17,  signed=False)
            self.RD_DONE      =  self._RD_DONE(    self,  Access.R,   0x00040000,  18,  signed=False)
            self.WR_DONE      =  self._WR_DONE(    self,  Access.R,   0x00080000,  19,  signed=False)

    class _RD_DATA(Register):

        class _DATA_ADC_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DATA_ADC_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DATA_ADC_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DATA_ADC_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RD_DATA", parent, access, address, signed)
            self.DATA_ADC_0  =  self._DATA_ADC_0(self,  Access.R,  0x000000FF,  0,  signed=False)
            self.DATA_ADC_1  =  self._DATA_ADC_1(self,  Access.R,  0x0000FF00,  8,  signed=False)

    class _STATUS(Register):

        class _RDY_ADC_0(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ONGOING  =  Option(0,  parent,  "ONGOING")
                    self.READY    =  Option(1,  parent,  "READY")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RDY_ADC_0", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _RDY_ADC_1(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ONGOING  =  Option(0,  parent,  "ONGOING")
                    self.READY    =  Option(1,  parent,  "READY")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RDY_ADC_1", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _I0_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I0_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I1_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I1_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I2_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I2_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AINU_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AINU_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AINV_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AINV_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AINW_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AINW_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AIN_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AIN_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VM_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VM_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VM_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VM_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_INT_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_INT_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_INT_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_INT_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_EXT_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_EXT_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_EXT_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_EXT_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I0_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I0_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I1_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I1_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I2_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I2_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AINU_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AINU_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AINV_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AINV_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AINW_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AINW_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AIN_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AIN_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_I_VALID(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_I_VALID", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_EXT_VALID(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_EXT_VALID", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_I_VALID_EXT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_I_VALID_EXT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _USE_ADC_I_VALID_EXT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("USE_ADC_I_VALID_EXT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_EXT_VALID_EXT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_EXT_VALID_EXT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _USE_ADC_EXT_VALID_EXT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("USE_ADC_EXT_VALID_EXT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SAR_SATURATED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SAR_SATURATED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _NO_ACK_ADC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("NO_ACK_ADC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I012_FAIL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I012_FAIL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("STATUS", parent, access, address, signed)
            self.RDY_ADC_0              =  self._RDY_ADC_0(            self,  Access.R,    0x00000001,  0,   signed=False)
            self.RDY_ADC_1              =  self._RDY_ADC_1(            self,  Access.R,    0x00000002,  1,   signed=False)
            self.I0_CLIPPED             =  self._I0_CLIPPED(           self,  Access.RWC,  0x00000004,  2,   signed=False)
            self.I1_CLIPPED             =  self._I1_CLIPPED(           self,  Access.RWC,  0x00000008,  3,   signed=False)
            self.I2_CLIPPED             =  self._I2_CLIPPED(           self,  Access.RWC,  0x00000010,  4,   signed=False)
            self.AINU_CLIPPED           =  self._AINU_CLIPPED(         self,  Access.RWC,  0x00000020,  5,   signed=False)
            self.AINV_CLIPPED           =  self._AINV_CLIPPED(         self,  Access.RWC,  0x00000040,  6,   signed=False)
            self.AINW_CLIPPED           =  self._AINW_CLIPPED(         self,  Access.RWC,  0x00000080,  7,   signed=False)
            self.AIN_CLIPPED            =  self._AIN_CLIPPED(          self,  Access.RWC,  0x00000100,  8,   signed=False)
            self.VM_CLIPPED             =  self._VM_CLIPPED(           self,  Access.RWC,  0x00000200,  9,   signed=False)
            self.VM_DONE                =  self._VM_DONE(              self,  Access.RWC,  0x00000400,  10,  signed=False)
            self.TEMP_INT_CLIPPED       =  self._TEMP_INT_CLIPPED(     self,  Access.RWC,  0x00000800,  11,  signed=False)
            self.TEMP_INT_DONE          =  self._TEMP_INT_DONE(        self,  Access.RWC,  0x00001000,  12,  signed=False)
            self.TEMP_EXT_CLIPPED       =  self._TEMP_EXT_CLIPPED(     self,  Access.RWC,  0x00002000,  13,  signed=False)
            self.TEMP_EXT_DONE          =  self._TEMP_EXT_DONE(        self,  Access.RWC,  0x00004000,  14,  signed=False)
            self.I0_DONE                =  self._I0_DONE(              self,  Access.RWC,  0x00008000,  15,  signed=False)
            self.I1_DONE                =  self._I1_DONE(              self,  Access.RWC,  0x00010000,  16,  signed=False)
            self.I2_DONE                =  self._I2_DONE(              self,  Access.RWC,  0x00020000,  17,  signed=False)
            self.AINU_DONE              =  self._AINU_DONE(            self,  Access.RWC,  0x00040000,  18,  signed=False)
            self.AINV_DONE              =  self._AINV_DONE(            self,  Access.RWC,  0x00080000,  19,  signed=False)
            self.AINW_DONE              =  self._AINW_DONE(            self,  Access.RWC,  0x00100000,  20,  signed=False)
            self.AIN_DONE               =  self._AIN_DONE(             self,  Access.RWC,  0x00200000,  21,  signed=False)
            self.ADC_I_VALID            =  self._ADC_I_VALID(          self,  Access.R,    0x00400000,  22,  signed=False)
            self.ADC_EXT_VALID          =  self._ADC_EXT_VALID(        self,  Access.R,    0x00800000,  23,  signed=False)
            self.ADC_I_VALID_EXT        =  self._ADC_I_VALID_EXT(      self,  Access.RW,   0x01000000,  24,  signed=False)
            self.USE_ADC_I_VALID_EXT    =  self._USE_ADC_I_VALID_EXT(  self,  Access.RW,   0x02000000,  25,  signed=False)
            self.ADC_EXT_VALID_EXT      =  self._ADC_EXT_VALID_EXT(    self,  Access.RW,   0x04000000,  26,  signed=False)
            self.USE_ADC_EXT_VALID_EXT  =  self._USE_ADC_EXT_VALID_EXT(self,  Access.RW,   0x08000000,  27,  signed=False)
            self.SAR_SATURATED          =  self._SAR_SATURATED(        self,  Access.RW,   0x30000000,  28,  signed=False)
            self.NO_ACK_ADC             =  self._NO_ACK_ADC(           self,  Access.RWC,  0x40000000,  30,  signed=False)
            self.I012_FAIL              =  self._I012_FAIL(            self,  Access.R,    0x80000000,  31,  signed=True)

    class _OFS_DATA(Register):

        class _OFS_SLCT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OFS_SLCT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OFS_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OFS_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("OFS_DATA", parent, access, address, signed)
            self.OFS_SLCT  =  self._OFS_SLCT(self,  Access.RW,  0x0000000F,  0,   signed=False)
            self.OFS_VAL   =  self._OFS_VAL( self,  Access.R,   0xFFFF0000,  16,  signed=True)

    class _I012(Register):

        class _I012(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I012", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I012_LIMIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I012_LIMIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("I012", parent, access, address, signed)
            self.I012        =  self._I012(      self,  Access.R,   0x0000FFFF,  0,   signed=True)
            self.I012_LIMIT  =  self._I012_LIMIT(self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("ADC", channel, block, width)
        self.CONFIG             =  self._CONFIG(           self,  Access.RW,   0x0080,  False)
        self.ADC_VERSION        =  self._ADC_VERSION(      self,  Access.R,    0x0081,  False)
        self.I1_I0_RAW          =  self._I1_I0_RAW(        self,  Access.RW,   0x0082,  False)
        self.VM_I2_RAW          =  self._VM_I2_RAW(        self,  Access.RW,   0x0083,  False)
        self.TEMP_RAW           =  self._TEMP_RAW(         self,  Access.RW,   0x0084,  False)
        self.AINV_AINU_RAW      =  self._AINV_AINU_RAW(    self,  Access.RW,   0x0085,  False)
        self.AIN_AINW_RAW       =  self._AIN_AINW_RAW(     self,  Access.RW,   0x0086,  False)
        self.SAMPLE_HOLD_TIMES  =  self._SAMPLE_HOLD_TIMES(self,  Access.RW,   0x0087,  False)
        self.RW_ADDR_DATA       =  self._RW_ADDR_DATA(     self,  Access.RW,   0x0088,  False)
        self.RD_DATA            =  self._RD_DATA(          self,  Access.R,    0x0089,  False)
        self.STATUS             =  self._STATUS(           self,  Access.RWC,  0x008A,  False)
        self.OFS_DATA           =  self._OFS_DATA(         self,  Access.RW,   0x008B,  False)
        self.I012               =  self._I012(             self,  Access.RW,   0x008C,  False)

class _MCC_ADC(RegisterGroup):

    class _I_GEN_CONFIG(Register):

        class _MEASUREMENT_MODE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.AUTOMATIC_SWITCH  =  Option(0,  parent,  "AUTOMATIC_SWITCH")
                    self.NO_SWITCH         =  Option(1,  parent,  "NO_SWITCH")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("MEASUREMENT_MODE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TRIGGER_POS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TRIGGER_POS", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("I_GEN_CONFIG", parent, access, address, signed)
            self.MEASUREMENT_MODE  =  self._MEASUREMENT_MODE(self,  Access.RW,  0x00000001,  0,   signed=False)
            self.STATUS            =  self._STATUS(          self,  Access.R,   0x00003000,  12,  signed=False)
            self.TRIGGER_POS       =  self._TRIGGER_POS(     self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _IW_IU(Register):

        class _IU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _IW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IW", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("IW_IU", parent, access, address, signed)
            self.IU  =  self._IU(self,  Access.R,  0x0000FFFF,  0,   signed=True)
            self.IW  =  self._IW(self,  Access.R,  0xFFFF0000,  16,  signed=True)

    class _IV(Register):

        class _IV(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IV", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("IV", parent, access, address, signed)
            self.IV  =  self._IV(self,  Access.R,  0x0000FFFF,  0,  signed=True)

    class _CSA_GAIN(Register):

        class _CSA_GAIN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.X1  =  Option(0,  parent,  "X1")
                    self.X2  =  Option(1,  parent,  "X2")
                    self.X3  =  Option(2,  parent,  "X3")
                    self.X4  =  Option(3,  parent,  "X4")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CSA_GAIN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _DYN_GAIN_ACT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DYN_GAIN_ACT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DYN_GAIN_ENA_2X(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DYN_GAIN_ENA_2X", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DYN_GAIN_ENA_3X(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DYN_GAIN_ENA_3X", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DYN_GAIN_EN_4X(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DYN_GAIN_EN_4X", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DYN_GAIN_HYST(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DYN_GAIN_HYST", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("CSA_GAIN", parent, access, address, signed)
            self.CSA_GAIN         =  self._CSA_GAIN(       self,  Access.RW,  0x00000003,  0,  signed=False)
            self.DYN_GAIN_ACT     =  self._DYN_GAIN_ACT(   self,  Access.R,   0x0000000C,  2,  signed=False)
            self.DYN_GAIN_ENA_2X  =  self._DYN_GAIN_ENA_2X(self,  Access.RW,  0x00000010,  4,  signed=False)
            self.DYN_GAIN_ENA_3X  =  self._DYN_GAIN_ENA_3X(self,  Access.RW,  0x00000020,  5,  signed=False)
            self.DYN_GAIN_EN_4X   =  self._DYN_GAIN_EN_4X( self,  Access.RW,  0x00000040,  6,  signed=False)
            self.DYN_GAIN_HYST    =  self._DYN_GAIN_HYST(  self,  Access.RW,  0x0000FF00,  8,  signed=False)

    class _EVENTS(Register):

        class _ADC_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_EXT_LIMIT_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_EXT_LIMIT_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_INT_LIMIT_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_INT_LIMIT_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CURRENT_OVERLAD_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CURRENT_OVERLAD_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("EVENTS", parent, access, address, signed)
            self.ADC_CLIPPED             =  self._ADC_CLIPPED(           self,  Access.RWC,  0x00000001,  0,  signed=False)
            self.DONE                    =  self._DONE(                  self,  Access.RWC,  0x00000002,  1,  signed=False)
            self.TEMP_EXT_LIMIT_STATUS   =  self._TEMP_EXT_LIMIT_STATUS( self,  Access.R,    0x00000010,  4,  signed=False)
            self.TEMP_INT_LIMIT_STATUS   =  self._TEMP_INT_LIMIT_STATUS( self,  Access.R,    0x00000020,  5,  signed=False)
            self.CURRENT_OVERLAD_STATUS  =  self._CURRENT_OVERLAD_STATUS(self,  Access.R,    0x00000040,  6,  signed=False)

    class _DYN_GAIN_LIMITS_4X_3X(Register):

        class _DYN_GAIN_LIMIT_3X(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DYN_GAIN_LIMIT_3X", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DYN_GAIN_LIMIT_4X(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DYN_GAIN_LIMIT_4X", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("DYN_GAIN_LIMITS_4X_3X", parent, access, address, signed)
            self.DYN_GAIN_LIMIT_3X  =  self._DYN_GAIN_LIMIT_3X(self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.DYN_GAIN_LIMIT_4X  =  self._DYN_GAIN_LIMIT_4X(self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _DYN_GAIN_LIMIT_2X(Register):

        class _DYN_GAIN_LIMIT_2X(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DYN_GAIN_LIMIT_2X", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("DYN_GAIN_LIMIT_2X", parent, access, address, signed)
            self.DYN_GAIN_LIMIT_2X  =  self._DYN_GAIN_LIMIT_2X(self,  Access.RW,  0x0000FFFF,  0,  signed=False)

    class _TEMP_LIMITS(Register):

        class _TEMP_EXT_LIMIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_EXT_LIMIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_INT_LIMIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_INT_LIMIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TEMP_LIMITS", parent, access, address, signed)
            self.TEMP_EXT_LIMIT  =  self._TEMP_EXT_LIMIT(self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.TEMP_INT_LIMIT  =  self._TEMP_INT_LIMIT(self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _CURRENT_OVERLOAD(Register):

        class _CURRENT_OVERLOAD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CURRENT_OVERLOAD", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("CURRENT_OVERLOAD", parent, access, address, signed)
            self.CURRENT_OVERLOAD  =  self._CURRENT_OVERLOAD(self,  Access.RW,  0x0000FFFF,  0,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("MCC_ADC", channel, block, width)
        self.I_GEN_CONFIG           =  self._I_GEN_CONFIG(         self,  Access.RW,   0x00C0,  False)
        self.IW_IU                  =  self._IW_IU(                self,  Access.R,    0x00C1,  False)
        self.IV                     =  self._IV(                   self,  Access.R,    0x00C2,  True)
        self.CSA_GAIN               =  self._CSA_GAIN(             self,  Access.RW,   0x00C3,  False)
        self.EVENTS                 =  self._EVENTS(               self,  Access.RWC,  0x00C4,  False)
        self.DYN_GAIN_LIMITS_4X_3X  =  self._DYN_GAIN_LIMITS_4X_3X(self,  Access.RW,   0x00C5,  False)
        self.DYN_GAIN_LIMIT_2X      =  self._DYN_GAIN_LIMIT_2X(    self,  Access.RW,   0x00C6,  False)
        self.TEMP_LIMITS            =  self._TEMP_LIMITS(          self,  Access.RW,   0x00C7,  False)
        self.CURRENT_OVERLOAD       =  self._CURRENT_OVERLOAD(     self,  Access.RW,   0x00C8,  False)

class _MCC_CONFIG(RegisterGroup):

    class _MOTOR_MOTION(Register):

        class _N_POLE_PAIRS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("N_POLE_PAIRS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _MOTOR_TYPE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NONE      =  Option(0,  parent,  "NONE")
                    self.DC        =  Option(1,  parent,  "DC")
                    self.RESERVED  =  Option(2,  parent,  "RESERVED")
                    self.BLDC      =  Option(3,  parent,  "BLDC")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("MOTOR_TYPE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _MOTION_MODE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.PWM_OFF        =  Option(0,   parent,  "PWM_OFF")
                    self.PWM_ON         =  Option(1,   parent,  "PWM_ON")
                    self.TORQUE         =  Option(2,   parent,  "TORQUE")
                    self.VELOCITY       =  Option(3,   parent,  "VELOCITY")
                    self.POSITION       =  Option(4,   parent,  "POSITION")
                    self.PRBS_UD        =  Option(5,   parent,  "PRBS_UD")
                    self.PRBS_FLUX      =  Option(6,   parent,  "PRBS_FLUX")
                    self.PRBS_TORQUE    =  Option(7,   parent,  "PRBS_TORQUE")
                    self.PRBS_VELOCITY  =  Option(8,   parent,  "PRBS_VELOCITY")
                    self.PRBS_POSITION  =  Option(9,   parent,  "PRBS_POSITION")
                    self.PWM_EXT        =  Option(10,  parent,  "PWM_EXT")
                    self.VOLTAGE_EXT    =  Option(11,  parent,  "VOLTAGE_EXT")
                    self.NO_ACTION_1    =  Option(12,  parent,  "NO_ACTION_1")
                    self.NO_ACTION_2    =  Option(13,  parent,  "NO_ACTION_2")
                    self.NO_ACTION_3    =  Option(14,  parent,  "NO_ACTION_3")
                    self.NO_ACTION_4    =  Option(15,  parent,  "NO_ACTION_4")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("MOTION_MODE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _RAMP_MODE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.RAMP_POSITION  =  Option(0,  parent,  "RAMP_POSITION")
                    self.RAMP_VELOCITY  =  Option(1,  parent,  "RAMP_VELOCITY")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_MODE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _RAMP_EN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.DISABLE  =  Option(0,  parent,  "DISABLE")
                    self.ENABLE   =  Option(1,  parent,  "ENABLE")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_EN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _RAMP_USE_PHI_E(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.DISABLE  =  Option(0,  parent,  "DISABLE")
                    self.ENABLE   =  Option(1,  parent,  "ENABLE")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_USE_PHI_E", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _EN_TORQUE_FF_ACC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_TORQUE_FF_ACC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_TORQUE_FF_STATIC_FRIC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_TORQUE_FF_STATIC_FRIC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_TORQUE_FF_VISC_FRIC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_TORQUE_FF_VISC_FRIC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_VELOCITY_FF(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_VELOCITY_FF", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("MOTOR_MOTION", parent, access, address, signed)
            self.N_POLE_PAIRS              =  self._N_POLE_PAIRS(            self,  Access.RW,  0x0000007F,  0,   signed=False)
            self.MOTOR_TYPE                =  self._MOTOR_TYPE(              self,  Access.RW,  0x00000180,  7,   signed=False)
            self.MOTION_MODE               =  self._MOTION_MODE(             self,  Access.RW,  0x00001E00,  9,   signed=False)
            self.RAMP_MODE                 =  self._RAMP_MODE(               self,  Access.RW,  0x00002000,  13,  signed=False)
            self.RAMP_EN                   =  self._RAMP_EN(                 self,  Access.RW,  0x00004000,  14,  signed=False)
            self.RAMP_USE_PHI_E            =  self._RAMP_USE_PHI_E(          self,  Access.RW,  0x00008000,  15,  signed=False)
            self.EN_TORQUE_FF_ACC          =  self._EN_TORQUE_FF_ACC(        self,  Access.RW,  0x00010000,  16,  signed=False)
            self.EN_TORQUE_FF_STATIC_FRIC  =  self._EN_TORQUE_FF_STATIC_FRIC(self,  Access.RW,  0x00020000,  17,  signed=False)
            self.EN_TORQUE_FF_VISC_FRIC    =  self._EN_TORQUE_FF_VISC_FRIC(  self,  Access.RW,  0x00040000,  18,  signed=False)
            self.EN_VELOCITY_FF            =  self._EN_VELOCITY_FF(          self,  Access.RW,  0x00080000,  19,  signed=False)

    class _GDRV(Register):

        class _SLEW_RATE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.SLEWRATE_100_V_PER_US  =  Option(0,  parent,  "SLEWRATE_100_V_PER_US")
                    self.SLEWRATE_200_V_PER_US  =  Option(1,  parent,  "SLEWRATE_200_V_PER_US")
                    self.SLEWRATE_400_V_PER_US  =  Option(2,  parent,  "SLEWRATE_400_V_PER_US")
                    self.NO_LIMIT               =  Option(3,  parent,  "NO_LIMIT")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SLEW_RATE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _LS_RES_ON(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.RES_200_MOHM  =  Option(0,  parent,  "RES_200_MOHM")
                    self.RES_112_MOHM  =  Option(1,  parent,  "RES_112_MOHM")
                    self.RES_78_MOHM   =  Option(2,  parent,  "RES_78_MOHM")
                    self.RES_50_MOHM   =  Option(3,  parent,  "RES_50_MOHM")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LS_RES_ON", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _OCP_DISABLE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.EXECUTED  =  Option(0,  parent,  "EXECUTED")
                    self.DISABLED  =  Option(1,  parent,  "DISABLED")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OCP_DISABLE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _OCP_VMODE_EN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.LOAD_CURRENT    =  Option(0,  parent,  "LOAD_CURRENT")
                    self.OUTPUT_VOLTAGE  =  Option(1,  parent,  "OUTPUT_VOLTAGE")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OCP_VMODE_EN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _OCP_DEGLITCH(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.DEGLITCH_300_NS   =  Option(0,  parent,  "DEGLITCH_300_NS")
                    self.DEGLITCH_600_NS   =  Option(1,  parent,  "DEGLITCH_600_NS")
                    self.DEGLITCH_1200_NS  =  Option(2,  parent,  "DEGLITCH_1200_NS")
                    self.DEGLITCH_2400_NS  =  Option(3,  parent,  "DEGLITCH_2400_NS")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OCP_DEGLITCH", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _OCP_AUTORETRY(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.RESTART_AFTER_1MS   =  Option(0,  parent,  "RESTART_AFTER_1MS")
                    self.RESTART_AFTER_5MS   =  Option(1,  parent,  "RESTART_AFTER_5MS")
                    self.RESTART_AFTER_50MS  =  Option(2,  parent,  "RESTART_AFTER_50MS")
                    self.NO_RETRY            =  Option(3,  parent,  "NO_RETRY")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OCP_AUTORETRY", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _DRV_EN_BIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DRV_EN_BIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEMP_LATCH(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.AUTO_RESTART  =  Option(0,  parent,  "AUTO_RESTART")
                    self.CLEAR         =  Option(1,  parent,  "CLEAR")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEMP_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _IREF_SEL(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.EXT_IREF  =  Option(0,  parent,  "EXT_IREF")
                    self.INT_IREF  =  Option(1,  parent,  "INT_IREF")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IREF_SEL", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _LP_MODE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LP_MODE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CHARGE_PUMP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CHARGE_PUMP", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("GDRV", parent, access, address, signed)
            self.SLEW_RATE      =  self._SLEW_RATE(    self,  Access.RW,  0x00000003,  0,   signed=False)
            self.LS_RES_ON      =  self._LS_RES_ON(    self,  Access.RW,  0x00000030,  4,   signed=False)
            self.OCP_DISABLE    =  self._OCP_DISABLE(  self,  Access.RW,  0x00000100,  8,   signed=False)
            self.OCP_VMODE_EN   =  self._OCP_VMODE_EN( self,  Access.RW,  0x00000200,  9,   signed=False)
            self.OCP_DEGLITCH   =  self._OCP_DEGLITCH( self,  Access.RW,  0x00000C00,  10,  signed=False)
            self.OCP_AUTORETRY  =  self._OCP_AUTORETRY(self,  Access.RW,  0x00003000,  12,  signed=False)
            self.DRV_EN_BIT     =  self._DRV_EN_BIT(   self,  Access.RW,  0x00010000,  16,  signed=False)
            self.TEMP_LATCH     =  self._TEMP_LATCH(   self,  Access.RW,  0x00100000,  20,  signed=False)
            self.IREF_SEL       =  self._IREF_SEL(     self,  Access.RW,  0x01000000,  24,  signed=False)
            self.LP_MODE        =  self._LP_MODE(      self,  Access.RW,  0x10000000,  28,  signed=False)
            self.CHARGE_PUMP    =  self._CHARGE_PUMP(  self,  Access.RW,  0x80000000,  31,  signed=False)

    class _PWM(Register):

        class _CHOP(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.OFF_FREE     =  Option(0,  parent,  "OFF_FREE")
                    self.OFF_LSON     =  Option(1,  parent,  "OFF_LSON")
                    self.OFF_HSON     =  Option(2,  parent,  "OFF_HSON")
                    self.OFF_FREE2    =  Option(3,  parent,  "OFF_FREE2")
                    self.OFF_FREE3    =  Option(4,  parent,  "OFF_FREE3")
                    self.LSPWM_HSOFF  =  Option(5,  parent,  "LSPWM_HSOFF")
                    self.HSPWM_LSOFF  =  Option(6,  parent,  "HSPWM_LSOFF")
                    self.CENTERED     =  Option(7,  parent,  "CENTERED")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CHOP", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _SV_MODE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.DISABLED       =  Option(0,  parent,  "DISABLED")
                    self.HARMONIC       =  Option(1,  parent,  "HARMONIC")
                    self.BOTTOM         =  Option(2,  parent,  "BOTTOM")
                    self.BOTTOM_OFFSET  =  Option(3,  parent,  "BOTTOM_OFFSET")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SV_MODE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _FLAT_BOTTOM_OFFSET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FLAT_BOTTOM_OFFSET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PWM", parent, access, address, signed)
            self.CHOP                =  self._CHOP(              self,  Access.RW,  0x00000007,  0,   signed=False)
            self.SV_MODE             =  self._SV_MODE(           self,  Access.RW,  0x00000030,  4,   signed=False)
            self.FLAT_BOTTOM_OFFSET  =  self._FLAT_BOTTOM_OFFSET(self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _PWM_PERIOD(Register):

        class _MAX_COUNT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("MAX_COUNT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AUTO_KIRCHOFF_LIM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AUTO_KIRCHOFF_LIM", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PWM_PERIOD", parent, access, address, signed)
            self.MAX_COUNT          =  self._MAX_COUNT(        self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.AUTO_KIRCHOFF_LIM  =  self._AUTO_KIRCHOFF_LIM(self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _BRAKE_CHOPPER_LIMITS(Register):

        class _LOWER_SWITCH_LIM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LOWER_SWITCH_LIM", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UPPER_SWITCH_LIM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UPPER_SWITCH_LIM", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("BRAKE_CHOPPER_LIMITS", parent, access, address, signed)
            self.LOWER_SWITCH_LIM  =  self._LOWER_SWITCH_LIM(self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.UPPER_SWITCH_LIM  =  self._UPPER_SWITCH_LIM(self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _MCC_STATUS(Register):

        class _SHRT2G_CH1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2G_CH1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2G_CH2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2G_CH2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2G_CH3(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2G_CH3", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2V_CH1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2V_CH1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2V_CH2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2V_CH2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2V_CH3(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2V_CH3", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OT_CH1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OT_CH1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OT_CH2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OT_CH2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OT_CH3(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OT_CH3", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2G_CH1_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2G_CH1_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2G_CH2_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2G_CH2_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2G_CH3_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2G_CH3_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2V_CH1_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2V_CH1_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2V_CH2_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2V_CH2_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SHRT2V_CH3_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SHRT2V_CH3_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OT_CH1_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OT_CH1_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OT_CH2_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OT_CH2_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OT_CH3_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OT_CH3_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("MCC_STATUS", parent, access, address, signed)
            self.SHRT2G_CH1        =  self._SHRT2G_CH1(      self,  Access.R,    0x00000001,  0,   signed=False)
            self.SHRT2G_CH2        =  self._SHRT2G_CH2(      self,  Access.R,    0x00000002,  1,   signed=False)
            self.SHRT2G_CH3        =  self._SHRT2G_CH3(      self,  Access.R,    0x00000004,  2,   signed=False)
            self.SHRT2V_CH1        =  self._SHRT2V_CH1(      self,  Access.R,    0x00000008,  3,   signed=False)
            self.SHRT2V_CH2        =  self._SHRT2V_CH2(      self,  Access.R,    0x00000010,  4,   signed=False)
            self.SHRT2V_CH3        =  self._SHRT2V_CH3(      self,  Access.R,    0x00000020,  5,   signed=False)
            self.OT_CH1            =  self._OT_CH1(          self,  Access.R,    0x00000040,  6,   signed=False)
            self.OT_CH2            =  self._OT_CH2(          self,  Access.R,    0x00000080,  7,   signed=False)
            self.OT_CH3            =  self._OT_CH3(          self,  Access.R,    0x00000100,  8,   signed=False)
            self.SHRT2G_CH1_LATCH  =  self._SHRT2G_CH1_LATCH(self,  Access.RWC,  0x00010000,  16,  signed=False)
            self.SHRT2G_CH2_LATCH  =  self._SHRT2G_CH2_LATCH(self,  Access.RWC,  0x00020000,  17,  signed=False)
            self.SHRT2G_CH3_LATCH  =  self._SHRT2G_CH3_LATCH(self,  Access.RWC,  0x00040000,  18,  signed=False)
            self.SHRT2V_CH1_LATCH  =  self._SHRT2V_CH1_LATCH(self,  Access.RWC,  0x00080000,  19,  signed=False)
            self.SHRT2V_CH2_LATCH  =  self._SHRT2V_CH2_LATCH(self,  Access.RWC,  0x00100000,  20,  signed=False)
            self.SHRT2V_CH3_LATCH  =  self._SHRT2V_CH3_LATCH(self,  Access.RWC,  0x00200000,  21,  signed=False)
            self.OT_CH1_LATCH      =  self._OT_CH1_LATCH(    self,  Access.RWC,  0x00400000,  22,  signed=False)
            self.OT_CH2_LATCH      =  self._OT_CH2_LATCH(    self,  Access.RWC,  0x00800000,  23,  signed=False)
            self.OT_CH3_LATCH      =  self._OT_CH3_LATCH(    self,  Access.RWC,  0x01000000,  24,  signed=False)

    class _TORQUE_FF_ACC_CONFIG(Register):

        class _RAMP_ACC_GAIN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_ACC_GAIN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_ACC_SHIFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_ACC_SHIFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TORQUE_FF_ACC_CONFIG", parent, access, address, signed)
            self.RAMP_ACC_GAIN   =  self._RAMP_ACC_GAIN( self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.RAMP_ACC_SHIFT  =  self._RAMP_ACC_SHIFT(self,  Access.RW,  0x00070000,  16,  signed=False)

    class _TORQUE_FF_VISC_FRIC_CONFIG(Register):

        class _RAMP_VEL_GAIN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_VEL_GAIN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RAMP_VEL_SHIFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RAMP_VEL_SHIFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TORQUE_FF_VISC_FRIC_CONFIG", parent, access, address, signed)
            self.RAMP_VEL_GAIN   =  self._RAMP_VEL_GAIN( self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.RAMP_VEL_SHIFT  =  self._RAMP_VEL_SHIFT(self,  Access.RW,  0x00070000,  16,  signed=False)

    class _TORQUE_FF_STATIC_FRIC(Register):

        class _TORQUE_FF_STATIC_FRIC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TORQUE_FF_STATIC_FRIC", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TORQUE_FF_STATIC_FRIC", parent, access, address, signed)
            self.TORQUE_FF_STATIC_FRIC  =  self._TORQUE_FF_STATIC_FRIC(self,  Access.RW,  0x0000FFFF,  0,  signed=True)

    class _TORQUE_FEEDFORWARD(Register):

        class _TORQUE_FEEDFORWARD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TORQUE_FEEDFORWARD", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TORQUE_FEEDFORWARD", parent, access, address, signed)
            self.TORQUE_FEEDFORWARD  =  self._TORQUE_FEEDFORWARD(self,  Access.R,  0x0000FFFF,  0,  signed=True)

    def __init__(self, channel, block, width):
        super().__init__("MCC_CONFIG", channel, block, width)
        self.MOTOR_MOTION                =  self._MOTOR_MOTION(              self,  Access.RW,   0x0100,  False)
        self.GDRV                        =  self._GDRV(                      self,  Access.RW,   0x0101,  False)
        self.PWM                         =  self._PWM(                       self,  Access.RW,   0x0102,  False)
        self.PWM_PERIOD                  =  self._PWM_PERIOD(                self,  Access.RW,   0x0103,  False)
        self.BRAKE_CHOPPER_LIMITS        =  self._BRAKE_CHOPPER_LIMITS(      self,  Access.RW,   0x0104,  False)
        self.MCC_STATUS                  =  self._MCC_STATUS(                self,  Access.RWC,  0x0105,  False)
        self.TORQUE_FF_ACC_CONFIG        =  self._TORQUE_FF_ACC_CONFIG(      self,  Access.RW,   0x0106,  False)
        self.TORQUE_FF_VISC_FRIC_CONFIG  =  self._TORQUE_FF_VISC_FRIC_CONFIG(self,  Access.RW,   0x0107,  False)
        self.TORQUE_FF_STATIC_FRIC       =  self._TORQUE_FF_STATIC_FRIC(     self,  Access.RW,   0x0108,  True)
        self.TORQUE_FEEDFORWARD          =  self._TORQUE_FEEDFORWARD(        self,  Access.R,    0x0109,  True)

class _FOC(RegisterGroup):

    class _PID_CONFIG(Register):

        class _KEEP_POS_TARGET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("KEEP_POS_TARGET", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OWR_TARGET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OWR_TARGET", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CURRENT_NORM_P(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CURRENT_NORM_P", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CURRENT_NORM_I(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CURRENT_NORM_I", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VELOCITY_NORM_P(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VELOCITY_NORM_P", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VELOCITY_NORM_I(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VELOCITY_NORM_I", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POSITION_NORM_P(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POSITION_NORM_P", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POSITION_NORM_I(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POSITION_NORM_I", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VEL_SCALE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VEL_SCALE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POS_SMPL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POS_SMPL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_CONFIG", parent, access, address, signed)
            self.KEEP_POS_TARGET  =  self._KEEP_POS_TARGET(self,  Access.RW,  0x00000001,  0,   signed=False)
            self.OWR_TARGET       =  self._OWR_TARGET(     self,  Access.RW,  0x00000002,  1,   signed=False)
            self.CURRENT_NORM_P   =  self._CURRENT_NORM_P( self,  Access.RW,  0x00000004,  2,   signed=False)
            self.CURRENT_NORM_I   =  self._CURRENT_NORM_I( self,  Access.RW,  0x00000008,  3,   signed=False)
            self.VELOCITY_NORM_P  =  self._VELOCITY_NORM_P(self,  Access.RW,  0x00000030,  4,   signed=False)
            self.VELOCITY_NORM_I  =  self._VELOCITY_NORM_I(self,  Access.RW,  0x000000C0,  6,   signed=False)
            self.POSITION_NORM_P  =  self._POSITION_NORM_P(self,  Access.RW,  0x00000300,  8,   signed=False)
            self.POSITION_NORM_I  =  self._POSITION_NORM_I(self,  Access.RW,  0x00000C00,  10,  signed=False)
            self.VEL_SCALE        =  self._VEL_SCALE(      self,  Access.RW,  0x0000F000,  12,  signed=False)
            self.POS_SMPL         =  self._POS_SMPL(       self,  Access.RW,  0x007F0000,  16,  signed=False)

    class _PID_U_S_MAX(Register):

        class _U_S_MAX(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("U_S_MAX", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_U_S_MAX", parent, access, address, signed)
            self.U_S_MAX  =  self._U_S_MAX(self,  Access.RW,  0x0000FFFF,  0,  signed=False)

    class _PID_FLUX_COEFF(Register):

        class _FLUX_I(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FLUX_I", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _FLUX_P(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FLUX_P", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_FLUX_COEFF", parent, access, address, signed)
            self.FLUX_I  =  self._FLUX_I(self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.FLUX_P  =  self._FLUX_P(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _PID_TORQUE_COEFF(Register):

        class _TORQUE_I(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TORQUE_I", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TORQUE_P(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TORQUE_P", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_TORQUE_COEFF", parent, access, address, signed)
            self.TORQUE_I  =  self._TORQUE_I(self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.TORQUE_P  =  self._TORQUE_P(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _PID_FIELDWEAK_COEFF(Register):

        class _FIELDWEAK_I(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FIELDWEAK_I", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _FIELDWEAK_P(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FIELDWEAK_P", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_FIELDWEAK_COEFF", parent, access, address, signed)
            self.FIELDWEAK_I  =  self._FIELDWEAK_I(self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.FIELDWEAK_P  =  self._FIELDWEAK_P(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _PID_VELOCITY_COEFF(Register):

        class _VELOCITY_I(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VELOCITY_I", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VELOCITY_P(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VELOCITY_P", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_VELOCITY_COEFF", parent, access, address, signed)
            self.VELOCITY_I  =  self._VELOCITY_I(self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.VELOCITY_P  =  self._VELOCITY_P(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _PID_POSITION_COEFF(Register):

        class _POSITION_I(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POSITION_I", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POSITION_P(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POSITION_P", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_COEFF", parent, access, address, signed)
            self.POSITION_I  =  self._POSITION_I(self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.POSITION_P  =  self._POSITION_P(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _PID_POSITION_TOLERANCE(Register):

        class _PID_POSITION_TOLERANCE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_POSITION_TOLERANCE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_TOLERANCE", parent, access, address, signed)
            self.PID_POSITION_TOLERANCE  =  self._PID_POSITION_TOLERANCE(self,  Access.RW,  0x7FFFFFFF,  0,  signed=False)

    class _PID_POSITION_TOLERANCE_DELAY(Register):

        class _PID_POSITION_TOLERANCE_DELAY(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_POSITION_TOLERANCE_DELAY", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_TOLERANCE_DELAY", parent, access, address, signed)
            self.PID_POSITION_TOLERANCE_DELAY  =  self._PID_POSITION_TOLERANCE_DELAY(self,  Access.RW,  0x0000FFFF,  0,  signed=False)

    class _PID_UQ_UD_LIMITS(Register):

        class _PID_UQ_UD_LIMITS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_UQ_UD_LIMITS", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_UQ_UD_LIMITS", parent, access, address, signed)
            self.PID_UQ_UD_LIMITS  =  self._PID_UQ_UD_LIMITS(self,  Access.RW,  0x0000FFFF,  0,  signed=True)

    class _PID_TORQUE_FLUX_LIMITS(Register):

        class _PID_FLUX_LIMIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_FLUX_LIMIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PID_TORQUE_LIMIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_TORQUE_LIMIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_TORQUE_FLUX_LIMITS", parent, access, address, signed)
            self.PID_FLUX_LIMIT    =  self._PID_FLUX_LIMIT(  self,  Access.RW,  0x00007FFF,  0,   signed=False)
            self.PID_TORQUE_LIMIT  =  self._PID_TORQUE_LIMIT(self,  Access.RW,  0x7FFF0000,  16,  signed=False)

    class _PID_VELOCITY_LIMIT(Register):

        class _PID_VELOCITY_LIMIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_VELOCITY_LIMIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_VELOCITY_LIMIT", parent, access, address, signed)
            self.PID_VELOCITY_LIMIT  =  self._PID_VELOCITY_LIMIT(self,  Access.RW,  0x7FFFFFFF,  0,  signed=False)

    class _PID_POSITION_LIMIT_LOW(Register):

        class _PID_POSITION_LIMIT_LOW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_POSITION_LIMIT_LOW", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_LIMIT_LOW", parent, access, address, signed)
            self.PID_POSITION_LIMIT_LOW  =  self._PID_POSITION_LIMIT_LOW(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PID_POSITION_LIMIT_HIGH(Register):

        class _PID_POSITION_LIMIT_HIGH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_POSITION_LIMIT_HIGH", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_LIMIT_HIGH", parent, access, address, signed)
            self.PID_POSITION_LIMIT_HIGH  =  self._PID_POSITION_LIMIT_HIGH(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PID_TORQUE_FLUX_TARGET(Register):

        class _PID_FLUX_TARGET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_FLUX_TARGET", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PID_TORQUE_TARGET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_TORQUE_TARGET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_TORQUE_FLUX_TARGET", parent, access, address, signed)
            self.PID_FLUX_TARGET    =  self._PID_FLUX_TARGET(  self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.PID_TORQUE_TARGET  =  self._PID_TORQUE_TARGET(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _PID_TORQUE_FLUX_OFFSET(Register):

        class _PID_FLUX_OFFSET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_FLUX_OFFSET", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PID_TORQUE_OFFSET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_TORQUE_OFFSET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_TORQUE_FLUX_OFFSET", parent, access, address, signed)
            self.PID_FLUX_OFFSET    =  self._PID_FLUX_OFFSET(  self,  Access.RW,  0x0000FFFF,  0,   signed=True)
            self.PID_TORQUE_OFFSET  =  self._PID_TORQUE_OFFSET(self,  Access.RW,  0xFFFF0000,  16,  signed=True)

    class _PID_VELOCITY_TARGET(Register):

        class _PID_VELOCITY_TARGET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_VELOCITY_TARGET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_VELOCITY_TARGET", parent, access, address, signed)
            self.PID_VELOCITY_TARGET  =  self._PID_VELOCITY_TARGET(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PID_VELOCITY_OFFSET(Register):

        class _PID_VELOCITY_OFFSET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_VELOCITY_OFFSET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_VELOCITY_OFFSET", parent, access, address, signed)
            self.PID_VELOCITY_OFFSET  =  self._PID_VELOCITY_OFFSET(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PID_POSITION_TARGET(Register):

        class _PID_POSITION_TARGET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_POSITION_TARGET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_TARGET", parent, access, address, signed)
            self.PID_POSITION_TARGET  =  self._PID_POSITION_TARGET(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PID_TORQUE_FLUX_ACTUAL(Register):

        class _PID_FLUX_ACTUAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_FLUX_ACTUAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PID_TORQUE_ACTUAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_TORQUE_ACTUAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_TORQUE_FLUX_ACTUAL", parent, access, address, signed)
            self.PID_FLUX_ACTUAL    =  self._PID_FLUX_ACTUAL(  self,  Access.R,  0x0000FFFF,  0,   signed=True)
            self.PID_TORQUE_ACTUAL  =  self._PID_TORQUE_ACTUAL(self,  Access.R,  0xFFFF0000,  16,  signed=True)

    class _PID_VELOCITY_ACTUAL(Register):

        class _PID_VELOCITY_ACTUAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_VELOCITY_ACTUAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_VELOCITY_ACTUAL", parent, access, address, signed)
            self.PID_VELOCITY_ACTUAL  =  self._PID_VELOCITY_ACTUAL(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _PID_POSITION_ACTUAL(Register):

        class _PID_POSITION_ACTUAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_POSITION_ACTUAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_ACTUAL", parent, access, address, signed)
            self.PID_POSITION_ACTUAL  =  self._PID_POSITION_ACTUAL(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PID_POSITION_ACTUAL_OFFSET(Register):

        class _PID_POSITION_ACTUAL_OFFSET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_POSITION_ACTUAL_OFFSET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_ACTUAL_OFFSET", parent, access, address, signed)
            self.PID_POSITION_ACTUAL_OFFSET  =  self._PID_POSITION_ACTUAL_OFFSET(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PID_TORQUE_ERROR(Register):

        class _PID_TORQUE_ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_TORQUE_ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_TORQUE_ERROR", parent, access, address, signed)
            self.PID_TORQUE_ERROR  =  self._PID_TORQUE_ERROR(self,  Access.R,  0x0000FFFF,  0,  signed=True)

    class _PID_FLUX_ERROR(Register):

        class _PID_FLUX_ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_FLUX_ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_FLUX_ERROR", parent, access, address, signed)
            self.PID_FLUX_ERROR  =  self._PID_FLUX_ERROR(self,  Access.R,  0x0000FFFF,  0,  signed=True)

    class _PID_VELOCITY_ERROR(Register):

        class _PID_VELOCITY_ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_VELOCITY_ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_VELOCITY_ERROR", parent, access, address, signed)
            self.PID_VELOCITY_ERROR  =  self._PID_VELOCITY_ERROR(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _PID_VELOCITY_ERROR_MAX(Register):

        class _PID_VELOCITY_ERROR_MAX(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_VELOCITY_ERROR_MAX", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_VELOCITY_ERROR_MAX", parent, access, address, signed)
            self.PID_VELOCITY_ERROR_MAX  =  self._PID_VELOCITY_ERROR_MAX(self,  Access.RW,  0x7FFFFFFF,  0,  signed=False)

    class _PID_POSITION_ERROR(Register):

        class _PID_POSITION_ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_POSITION_ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_ERROR", parent, access, address, signed)
            self.PID_POSITION_ERROR  =  self._PID_POSITION_ERROR(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _PID_POSITION_ERROR_MAX(Register):

        class _PID_POSITION_ERROR_MAX(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_POSITION_ERROR_MAX", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_ERROR_MAX", parent, access, address, signed)
            self.PID_POSITION_ERROR_MAX  =  self._PID_POSITION_ERROR_MAX(self,  Access.RW,  0x7FFFFFFF,  0,  signed=False)

    class _PID_TORQUE_INTEGRATOR(Register):

        class _PID_TORQUE_INTEGRATOR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_TORQUE_INTEGRATOR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_TORQUE_INTEGRATOR", parent, access, address, signed)
            self.PID_TORQUE_INTEGRATOR  =  self._PID_TORQUE_INTEGRATOR(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PID_FLUX_INTEGRATOR(Register):

        class _PID_FLUX_INTEGRATOR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_FLUX_INTEGRATOR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_FLUX_INTEGRATOR", parent, access, address, signed)
            self.PID_FLUX_INTEGRATOR  =  self._PID_FLUX_INTEGRATOR(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PID_VELOCITY_INTEGRATOR(Register):

        class _PID_VELOCITY_INTEGRATOR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_VELOCITY_INTEGRATOR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_VELOCITY_INTEGRATOR", parent, access, address, signed)
            self.PID_VELOCITY_INTEGRATOR  =  self._PID_VELOCITY_INTEGRATOR(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PID_POSITION_INTEGRATOR(Register):

        class _PID_POSITION_INTEGRATOR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PID_POSITION_INTEGRATOR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PID_POSITION_INTEGRATOR", parent, access, address, signed)
            self.PID_POSITION_INTEGRATOR  =  self._PID_POSITION_INTEGRATOR(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _PIDIN_TORQUE_FLUX_TARGET(Register):

        class _PIDIN_FLUX_TARGET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIDIN_FLUX_TARGET", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIDIN_TORQUE_TARGET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIDIN_TORQUE_TARGET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PIDIN_TORQUE_FLUX_TARGET", parent, access, address, signed)
            self.PIDIN_FLUX_TARGET    =  self._PIDIN_FLUX_TARGET(  self,  Access.R,  0x0000FFFF,  0,   signed=True)
            self.PIDIN_TORQUE_TARGET  =  self._PIDIN_TORQUE_TARGET(self,  Access.R,  0xFFFF0000,  16,  signed=True)

    class _PIDIN_VELOCITY_TARGET(Register):

        class _PIDIN_VELOCITY_TARGET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIDIN_VELOCITY_TARGET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PIDIN_VELOCITY_TARGET", parent, access, address, signed)
            self.PIDIN_VELOCITY_TARGET  =  self._PIDIN_VELOCITY_TARGET(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _PIDIN_POSITION_TARGET(Register):

        class _PIDIN_POSITION_TARGET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIDIN_POSITION_TARGET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PIDIN_POSITION_TARGET", parent, access, address, signed)
            self.PIDIN_POSITION_TARGET  =  self._PIDIN_POSITION_TARGET(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _PIDIN_TORQUE_FLUX_TARGET_LIMITED(Register):

        class _PIDIN_FLUX_TARGET_LIMITED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIDIN_FLUX_TARGET_LIMITED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PIDIN_TORQUE_TARGET_LIMITED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIDIN_TORQUE_TARGET_LIMITED", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PIDIN_TORQUE_FLUX_TARGET_LIMITED", parent, access, address, signed)
            self.PIDIN_FLUX_TARGET_LIMITED    =  self._PIDIN_FLUX_TARGET_LIMITED(  self,  Access.R,  0x0000FFFF,  0,   signed=True)
            self.PIDIN_TORQUE_TARGET_LIMITED  =  self._PIDIN_TORQUE_TARGET_LIMITED(self,  Access.R,  0xFFFF0000,  16,  signed=True)

    class _PIDIN_VELOCITY_TARGET_LIMITED(Register):

        class _PIDIN_VELOCITY_TARGET_LIMITED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIDIN_VELOCITY_TARGET_LIMITED", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PIDIN_VELOCITY_TARGET_LIMITED", parent, access, address, signed)
            self.PIDIN_VELOCITY_TARGET_LIMITED  =  self._PIDIN_VELOCITY_TARGET_LIMITED(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _PIDIN_POSITION_TARGET_LIMITED(Register):

        class _PIDIN_POSITION_TARGET_LIMITED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PIDIN_POSITION_TARGET_LIMITED", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PIDIN_POSITION_TARGET_LIMITED", parent, access, address, signed)
            self.PIDIN_POSITION_TARGET_LIMITED  =  self._PIDIN_POSITION_TARGET_LIMITED(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _FOC_IBETA_IALPHA(Register):

        class _IALPHA(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IALPHA", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _IBETA(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IBETA", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("FOC_IBETA_IALPHA", parent, access, address, signed)
            self.IALPHA  =  self._IALPHA(self,  Access.R,  0x0000FFFF,  0,   signed=True)
            self.IBETA   =  self._IBETA( self,  Access.R,  0xFFFF0000,  16,  signed=True)

    class _FOC_IQ_ID(Register):

        class _ID(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ID", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _IQ(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IQ", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("FOC_IQ_ID", parent, access, address, signed)
            self.ID  =  self._ID(self,  Access.R,  0x0000FFFF,  0,   signed=True)
            self.IQ  =  self._IQ(self,  Access.R,  0xFFFF0000,  16,  signed=True)

    class _FOC_UQ_UD(Register):

        class _UD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UQ(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UQ", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("FOC_UQ_UD", parent, access, address, signed)
            self.UD  =  self._UD(self,  Access.R,  0x0000FFFF,  0,   signed=False)
            self.UQ  =  self._UQ(self,  Access.R,  0xFFFF0000,  16,  signed=False)

    class _FOC_UQ_UD_LIMITED(Register):

        class _UD_LIMITED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UD_LIMITED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UQ_LIMITED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UQ_LIMITED", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("FOC_UQ_UD_LIMITED", parent, access, address, signed)
            self.UD_LIMITED  =  self._UD_LIMITED(self,  Access.R,  0x0000FFFF,  0,   signed=True)
            self.UQ_LIMITED  =  self._UQ_LIMITED(self,  Access.R,  0xFFFF0000,  16,  signed=True)

    class _FOC_UBETA_UALPHA(Register):

        class _UALPHA(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UALPHA", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UBETA(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UBETA", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("FOC_UBETA_UALPHA", parent, access, address, signed)
            self.UALPHA  =  self._UALPHA(self,  Access.R,  0x0000FFFF,  0,   signed=True)
            self.UBETA   =  self._UBETA( self,  Access.R,  0xFFFF0000,  16,  signed=True)

    class _FOC_UW_UU(Register):

        class _UU(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UU", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UW(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UW", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("FOC_UW_UU", parent, access, address, signed)
            self.UU  =  self._UU(self,  Access.R,  0x0000FFFF,  0,   signed=True)
            self.UW  =  self._UW(self,  Access.R,  0xFFFF0000,  16,  signed=True)

    class _FOC_UV(Register):

        class _UV(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UV", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("FOC_UV", parent, access, address, signed)
            self.UV  =  self._UV(self,  Access.R,  0x0000FFFF,  0,  signed=True)

    class _PWM_V_U(Register):

        class _PWM_U(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_U", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWM_V(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_V", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PWM_V_U", parent, access, address, signed)
            self.PWM_U  =  self._PWM_U(self,  Access.R,  0x0000FFFF,  0,   signed=False)
            self.PWM_V  =  self._PWM_V(self,  Access.R,  0xFFFF0000,  16,  signed=False)

    class _PWM_W(Register):

        class _PWM_W(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_W", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PWM_W", parent, access, address, signed)
            self.PWM_W  =  self._PWM_W(self,  Access.R,  0x0000FFFF,  0,  signed=False)

    class _FOC_STATUS(Register):

        class _FOC_STATUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FOC_STATUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("FOC_STATUS", parent, access, address, signed)
            self.FOC_STATUS  =  self._FOC_STATUS(self,  Access.R,  0x0000000F,  0,  signed=False)

    class _U_S_ACTUAL_I_S_ACTUAL(Register):

        class _I_S_ACTUAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I_S_ACTUAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _U_S_ACTUAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("U_S_ACTUAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("U_S_ACTUAL_I_S_ACTUAL", parent, access, address, signed)
            self.I_S_ACTUAL  =  self._I_S_ACTUAL(self,  Access.R,  0x0000FFFF,  0,   signed=False)
            self.U_S_ACTUAL  =  self._U_S_ACTUAL(self,  Access.R,  0xFFFF0000,  16,  signed=False)

    class _P_MOTOR(Register):

        class _P_MOTOR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("P_MOTOR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("P_MOTOR", parent, access, address, signed)
            self.P_MOTOR  =  self._P_MOTOR(self,  Access.R,  0xFFFFFFFF,  0,  signed=False)

    class _I_T_ACTUAL(Register):

        class _I_T_ACTUAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I_T_ACTUAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("I_T_ACTUAL", parent, access, address, signed)
            self.I_T_ACTUAL  =  self._I_T_ACTUAL(self,  Access.R,  0x0000FFFF,  0,  signed=False)

    class _PRBS_AMPLITUDE(Register):

        class _PRBS_AMPLITUDE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PRBS_AMPLITUDE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PRBS_AMPLITUDE", parent, access, address, signed)
            self.PRBS_AMPLITUDE  =  self._PRBS_AMPLITUDE(self,  Access.RW,  0xFFFFFFFF,  0,  signed=False)

    class _PRBS_DOWN_SAMPLING_RATIO(Register):

        class _PRBS_DOWN_SAMPLING_RATIO(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PRBS_DOWN_SAMPLING_RATIO", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PRBS_DOWN_SAMPLING_RATIO", parent, access, address, signed)
            self.PRBS_DOWN_SAMPLING_RATIO  =  self._PRBS_DOWN_SAMPLING_RATIO(self,  Access.RW,  0x000000FF,  0,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("FOC", channel, block, width)
        self.PID_CONFIG                        =  self._PID_CONFIG(                      self,  Access.RW,  0x0140,  False)
        self.PID_U_S_MAX                       =  self._PID_U_S_MAX(                     self,  Access.RW,  0x0141,  False)
        self.PID_FLUX_COEFF                    =  self._PID_FLUX_COEFF(                  self,  Access.RW,  0x0142,  False)
        self.PID_TORQUE_COEFF                  =  self._PID_TORQUE_COEFF(                self,  Access.RW,  0x0143,  False)
        self.PID_FIELDWEAK_COEFF               =  self._PID_FIELDWEAK_COEFF(             self,  Access.RW,  0x0144,  False)
        self.PID_VELOCITY_COEFF                =  self._PID_VELOCITY_COEFF(              self,  Access.RW,  0x0145,  False)
        self.PID_POSITION_COEFF                =  self._PID_POSITION_COEFF(              self,  Access.RW,  0x0146,  False)
        self.PID_POSITION_TOLERANCE            =  self._PID_POSITION_TOLERANCE(          self,  Access.RW,  0x0147,  False)
        self.PID_POSITION_TOLERANCE_DELAY      =  self._PID_POSITION_TOLERANCE_DELAY(    self,  Access.RW,  0x0148,  False)
        self.PID_UQ_UD_LIMITS                  =  self._PID_UQ_UD_LIMITS(                self,  Access.RW,  0x0149,  True)
        self.PID_TORQUE_FLUX_LIMITS            =  self._PID_TORQUE_FLUX_LIMITS(          self,  Access.RW,  0x014A,  False)
        self.PID_VELOCITY_LIMIT                =  self._PID_VELOCITY_LIMIT(              self,  Access.RW,  0x014B,  False)
        self.PID_POSITION_LIMIT_LOW            =  self._PID_POSITION_LIMIT_LOW(          self,  Access.RW,  0x014C,  True)
        self.PID_POSITION_LIMIT_HIGH           =  self._PID_POSITION_LIMIT_HIGH(         self,  Access.RW,  0x014D,  True)
        self.PID_TORQUE_FLUX_TARGET            =  self._PID_TORQUE_FLUX_TARGET(          self,  Access.RW,  0x014E,  False)
        self.PID_TORQUE_FLUX_OFFSET            =  self._PID_TORQUE_FLUX_OFFSET(          self,  Access.RW,  0x014F,  False)
        self.PID_VELOCITY_TARGET               =  self._PID_VELOCITY_TARGET(             self,  Access.RW,  0x0150,  True)
        self.PID_VELOCITY_OFFSET               =  self._PID_VELOCITY_OFFSET(             self,  Access.RW,  0x0151,  True)
        self.PID_POSITION_TARGET               =  self._PID_POSITION_TARGET(             self,  Access.RW,  0x0152,  True)
        self.PID_TORQUE_FLUX_ACTUAL            =  self._PID_TORQUE_FLUX_ACTUAL(          self,  Access.R,   0x0153,  False)
        self.PID_VELOCITY_ACTUAL               =  self._PID_VELOCITY_ACTUAL(             self,  Access.R,   0x0154,  True)
        self.PID_POSITION_ACTUAL               =  self._PID_POSITION_ACTUAL(             self,  Access.RW,  0x0155,  True)
        self.PID_POSITION_ACTUAL_OFFSET        =  self._PID_POSITION_ACTUAL_OFFSET(      self,  Access.RW,  0x0156,  True)
        self.PID_TORQUE_ERROR                  =  self._PID_TORQUE_ERROR(                self,  Access.R,   0x0157,  True)
        self.PID_FLUX_ERROR                    =  self._PID_FLUX_ERROR(                  self,  Access.R,   0x0158,  True)
        self.PID_VELOCITY_ERROR                =  self._PID_VELOCITY_ERROR(              self,  Access.R,   0x0159,  True)
        self.PID_VELOCITY_ERROR_MAX            =  self._PID_VELOCITY_ERROR_MAX(          self,  Access.RW,  0x015A,  False)
        self.PID_POSITION_ERROR                =  self._PID_POSITION_ERROR(              self,  Access.R,   0x015B,  True)
        self.PID_POSITION_ERROR_MAX            =  self._PID_POSITION_ERROR_MAX(          self,  Access.RW,  0x015C,  False)
        self.PID_TORQUE_INTEGRATOR             =  self._PID_TORQUE_INTEGRATOR(           self,  Access.RW,  0x015D,  True)
        self.PID_FLUX_INTEGRATOR               =  self._PID_FLUX_INTEGRATOR(             self,  Access.RW,  0x015E,  True)
        self.PID_VELOCITY_INTEGRATOR           =  self._PID_VELOCITY_INTEGRATOR(         self,  Access.RW,  0x015F,  True)
        self.PID_POSITION_INTEGRATOR           =  self._PID_POSITION_INTEGRATOR(         self,  Access.RW,  0x0160,  True)
        self.PIDIN_TORQUE_FLUX_TARGET          =  self._PIDIN_TORQUE_FLUX_TARGET(        self,  Access.R,   0x0161,  False)
        self.PIDIN_VELOCITY_TARGET             =  self._PIDIN_VELOCITY_TARGET(           self,  Access.R,   0x0162,  True)
        self.PIDIN_POSITION_TARGET             =  self._PIDIN_POSITION_TARGET(           self,  Access.R,   0x0163,  True)
        self.PIDIN_TORQUE_FLUX_TARGET_LIMITED  =  self._PIDIN_TORQUE_FLUX_TARGET_LIMITED(self,  Access.R,   0x0164,  False)
        self.PIDIN_VELOCITY_TARGET_LIMITED     =  self._PIDIN_VELOCITY_TARGET_LIMITED(   self,  Access.R,   0x0165,  True)
        self.PIDIN_POSITION_TARGET_LIMITED     =  self._PIDIN_POSITION_TARGET_LIMITED(   self,  Access.R,   0x0166,  True)
        self.FOC_IBETA_IALPHA                  =  self._FOC_IBETA_IALPHA(                self,  Access.R,   0x0167,  False)
        self.FOC_IQ_ID                         =  self._FOC_IQ_ID(                       self,  Access.R,   0x0168,  False)
        self.FOC_UQ_UD                         =  self._FOC_UQ_UD(                       self,  Access.R,   0x0169,  False)
        self.FOC_UQ_UD_LIMITED                 =  self._FOC_UQ_UD_LIMITED(               self,  Access.R,   0x016A,  False)
        self.FOC_UBETA_UALPHA                  =  self._FOC_UBETA_UALPHA(                self,  Access.R,   0x016B,  False)
        self.FOC_UW_UU                         =  self._FOC_UW_UU(                       self,  Access.R,   0x016C,  False)
        self.FOC_UV                            =  self._FOC_UV(                          self,  Access.R,   0x016D,  True)
        self.PWM_V_U                           =  self._PWM_V_U(                         self,  Access.R,   0x016E,  False)
        self.PWM_W                             =  self._PWM_W(                           self,  Access.R,   0x016F,  False)
        self.FOC_STATUS                        =  self._FOC_STATUS(                      self,  Access.R,   0x0170,  False)
        self.U_S_ACTUAL_I_S_ACTUAL             =  self._U_S_ACTUAL_I_S_ACTUAL(           self,  Access.R,   0x0171,  False)
        self.P_MOTOR                           =  self._P_MOTOR(                         self,  Access.R,   0x0172,  False)
        self.I_T_ACTUAL                        =  self._I_T_ACTUAL(                      self,  Access.R,   0x0173,  False)
        self.PRBS_AMPLITUDE                    =  self._PRBS_AMPLITUDE(                  self,  Access.RW,  0x0174,  False)
        self.PRBS_DOWN_SAMPLING_RATIO          =  self._PRBS_DOWN_SAMPLING_RATIO(        self,  Access.RW,  0x0175,  False)

class _BIQUAD(RegisterGroup):

    class _BIQUAD_EN(Register):

        class _VELOCITY_EN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.OFF  =  Option(0,  parent,  "OFF")
                    self.ON   =  Option(1,  parent,  "ON")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VELOCITY_EN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _TORQUE_EN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.OFF  =  Option(0,  parent,  "OFF")
                    self.ON   =  Option(1,  parent,  "ON")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TORQUE_EN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        def __init__(self, parent, access, address, signed):
            super().__init__("BIQUAD_EN", parent, access, address, signed)
            self.VELOCITY_EN  =  self._VELOCITY_EN(self,  Access.RW,  0x00000001,  0,  signed=False)
            self.TORQUE_EN    =  self._TORQUE_EN(  self,  Access.RW,  0x00000002,  1,  signed=False)

    class _VELOCITY_A1(Register):

        class _COEFF_VELOCITY_A1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COEFF_VELOCITY_A1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VELOCITY_A1", parent, access, address, signed)
            self.COEFF_VELOCITY_A1  =  self._COEFF_VELOCITY_A1(self,  Access.RW,  0x00FFFFFF,  0,  signed=True)

    class _VELOCITY_A2(Register):

        class _COEFF_VELOCITY_A2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COEFF_VELOCITY_A2", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VELOCITY_A2", parent, access, address, signed)
            self.COEFF_VELOCITY_A2  =  self._COEFF_VELOCITY_A2(self,  Access.RW,  0x00FFFFFF,  0,  signed=True)

    class _VELOCITY_B0(Register):

        class _COEFF_VELOCITY_B0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COEFF_VELOCITY_B0", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VELOCITY_B0", parent, access, address, signed)
            self.COEFF_VELOCITY_B0  =  self._COEFF_VELOCITY_B0(self,  Access.RW,  0x00FFFFFF,  0,  signed=True)

    class _VELOCITY_B1(Register):

        class _COEFF_VELOCITY_B1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COEFF_VELOCITY_B1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VELOCITY_B1", parent, access, address, signed)
            self.COEFF_VELOCITY_B1  =  self._COEFF_VELOCITY_B1(self,  Access.RW,  0x00FFFFFF,  0,  signed=True)

    class _VELOCITY_B2(Register):

        class _COEFF_VELOCITY_B2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COEFF_VELOCITY_B2", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VELOCITY_B2", parent, access, address, signed)
            self.COEFF_VELOCITY_B2  =  self._COEFF_VELOCITY_B2(self,  Access.RW,  0x00FFFFFF,  0,  signed=True)

    class _TORQUE_A1(Register):

        class _COEFF_TORQUE_A1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COEFF_TORQUE_A1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TORQUE_A1", parent, access, address, signed)
            self.COEFF_TORQUE_A1  =  self._COEFF_TORQUE_A1(self,  Access.RW,  0x00FFFFFF,  0,  signed=True)

    class _TORQUE_A2(Register):

        class _COEFF_TORQUE_A2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COEFF_TORQUE_A2", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TORQUE_A2", parent, access, address, signed)
            self.COEFF_TORQUE_A2  =  self._COEFF_TORQUE_A2(self,  Access.RW,  0x00FFFFFF,  0,  signed=True)

    class _TORQUE_B0(Register):

        class _COEFF_TORQUE_B0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COEFF_TORQUE_B0", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TORQUE_B0", parent, access, address, signed)
            self.COEFF_TORQUE_B0  =  self._COEFF_TORQUE_B0(self,  Access.RW,  0x00FFFFFF,  0,  signed=True)

    class _TORQUE_B1(Register):

        class _COEFF_TORQUE_B1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COEFF_TORQUE_B1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TORQUE_B1", parent, access, address, signed)
            self.COEFF_TORQUE_B1  =  self._COEFF_TORQUE_B1(self,  Access.RW,  0x00FFFFFF,  0,  signed=True)

    class _TORQUE_B2(Register):

        class _COEFF_TORQUE_B2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COEFF_TORQUE_B2", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TORQUE_B2", parent, access, address, signed)
            self.COEFF_TORQUE_B2  =  self._COEFF_TORQUE_B2(self,  Access.RW,  0x00FFFFFF,  0,  signed=True)

    def __init__(self, channel, block, width):
        super().__init__("BIQUAD", channel, block, width)
        self.BIQUAD_EN    =  self._BIQUAD_EN(  self,  Access.RW,  0x0180,  False)
        self.VELOCITY_A1  =  self._VELOCITY_A1(self,  Access.RW,  0x0181,  True)
        self.VELOCITY_A2  =  self._VELOCITY_A2(self,  Access.RW,  0x0182,  True)
        self.VELOCITY_B0  =  self._VELOCITY_B0(self,  Access.RW,  0x0183,  True)
        self.VELOCITY_B1  =  self._VELOCITY_B1(self,  Access.RW,  0x0184,  True)
        self.VELOCITY_B2  =  self._VELOCITY_B2(self,  Access.RW,  0x0185,  True)
        self.TORQUE_A1    =  self._TORQUE_A1(  self,  Access.RW,  0x0186,  True)
        self.TORQUE_A2    =  self._TORQUE_A2(  self,  Access.RW,  0x0187,  True)
        self.TORQUE_B0    =  self._TORQUE_B0(  self,  Access.RW,  0x0188,  True)
        self.TORQUE_B1    =  self._TORQUE_B1(  self,  Access.RW,  0x0189,  True)
        self.TORQUE_B2    =  self._TORQUE_B2(  self,  Access.RW,  0x018A,  True)

class _RAMPER(RegisterGroup):

    class _TIME_CONFIG(Register):

        class _T_ZEROWAIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("T_ZEROWAIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _T_VMAX(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("T_VMAX", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TIME_CONFIG", parent, access, address, signed)
            self.T_ZEROWAIT  =  self._T_ZEROWAIT(self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.T_VMAX      =  self._T_VMAX(    self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _SWITCH_MODE(Register):

        class _STOP_REF_L_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STOP_REF_L_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STOP_REF_R_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STOP_REF_R_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STOP_REF_H_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STOP_REF_H_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STOP_REF_L_POL(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NON_INVERTED  =  Option(0,  parent,  "NON_INVERTED")
                    self.INVERTED      =  Option(1,  parent,  "INVERTED")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STOP_REF_L_POL", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _STOP_REF_R_POL(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NON_INVERTED  =  Option(0,  parent,  "NON_INVERTED")
                    self.INVERTED      =  Option(1,  parent,  "INVERTED")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STOP_REF_R_POL", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _STOP_REF_H_POL(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NON_INVERTED  =  Option(0,  parent,  "NON_INVERTED")
                    self.INVERTED      =  Option(1,  parent,  "INVERTED")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STOP_REF_H_POL", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _SWAP_RAMP_REF_LR(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NOT_SWAPPED  =  Option(0,  parent,  "NOT_SWAPPED")
                    self.SWAPPED      =  Option(1,  parent,  "SWAPPED")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SWAP_RAMP_REF_LR", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _LATCH_REF_L_ACTIVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LATCH_REF_L_ACTIVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LATCH_REF_L_INACTIVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LATCH_REF_L_INACTIVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LATCH_REF_R_ACTIVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LATCH_REF_R_ACTIVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LATCH_REF_R_INACTIVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LATCH_REF_R_INACTIVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LATCH_REF_H_ACTIVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LATCH_REF_H_ACTIVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LATCH_REF_H_INACTIVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LATCH_REF_H_INACTIVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LATCH_ENCODER_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LATCH_ENCODER_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STALL_STOP_EN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.DISABLE  =  Option(0,  parent,  "DISABLE")
                    self.ENABLE   =  Option(1,  parent,  "ENABLE")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STALL_STOP_EN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _SOFTSTOP_EN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.HARD_STOP  =  Option(0,  parent,  "HARD_STOP")
                    self.SOFT_STOP  =  Option(1,  parent,  "SOFT_STOP")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SOFTSTOP_EN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _SW_HARD_STOP(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.DISABLE  =  Option(0,  parent,  "DISABLE")
                    self.ENABLE   =  Option(1,  parent,  "ENABLE")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SW_HARD_STOP", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _STOP_ON_POS_DEVIATION(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STOP_ON_POS_DEVIATION", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STOP_ON_VEL_DEVIATION(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STOP_ON_VEL_DEVIATION", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("SWITCH_MODE", parent, access, address, signed)
            self.STOP_REF_L_EN          =  self._STOP_REF_L_EN(        self,  Access.RW,  0x00000001,  0,   signed=False)
            self.STOP_REF_R_EN          =  self._STOP_REF_R_EN(        self,  Access.RW,  0x00000002,  1,   signed=False)
            self.STOP_REF_H_EN          =  self._STOP_REF_H_EN(        self,  Access.RW,  0x00000004,  2,   signed=False)
            self.STOP_REF_L_POL         =  self._STOP_REF_L_POL(       self,  Access.RW,  0x00000008,  3,   signed=False)
            self.STOP_REF_R_POL         =  self._STOP_REF_R_POL(       self,  Access.RW,  0x00000010,  4,   signed=False)
            self.STOP_REF_H_POL         =  self._STOP_REF_H_POL(       self,  Access.RW,  0x00000020,  5,   signed=False)
            self.SWAP_RAMP_REF_LR       =  self._SWAP_RAMP_REF_LR(     self,  Access.RW,  0x00000040,  6,   signed=False)
            self.LATCH_REF_L_ACTIVE     =  self._LATCH_REF_L_ACTIVE(   self,  Access.RW,  0x00000080,  7,   signed=False)
            self.LATCH_REF_L_INACTIVE   =  self._LATCH_REF_L_INACTIVE( self,  Access.RW,  0x00000100,  8,   signed=False)
            self.LATCH_REF_R_ACTIVE     =  self._LATCH_REF_R_ACTIVE(   self,  Access.RW,  0x00000200,  9,   signed=False)
            self.LATCH_REF_R_INACTIVE   =  self._LATCH_REF_R_INACTIVE( self,  Access.RW,  0x00000400,  10,  signed=False)
            self.LATCH_REF_H_ACTIVE     =  self._LATCH_REF_H_ACTIVE(   self,  Access.RW,  0x00000800,  11,  signed=False)
            self.LATCH_REF_H_INACTIVE   =  self._LATCH_REF_H_INACTIVE( self,  Access.RW,  0x00001000,  12,  signed=False)
            self.LATCH_ENCODER_EN       =  self._LATCH_ENCODER_EN(     self,  Access.RW,  0x00002000,  13,  signed=False)
            self.STALL_STOP_EN          =  self._STALL_STOP_EN(        self,  Access.RW,  0x00004000,  14,  signed=False)
            self.SOFTSTOP_EN            =  self._SOFTSTOP_EN(          self,  Access.RW,  0x00008000,  15,  signed=False)
            self.SW_HARD_STOP           =  self._SW_HARD_STOP(         self,  Access.RW,  0x00010000,  16,  signed=False)
            self.STOP_ON_POS_DEVIATION  =  self._STOP_ON_POS_DEVIATION(self,  Access.RW,  0x00020000,  17,  signed=False)
            self.STOP_ON_VEL_DEVIATION  =  self._STOP_ON_VEL_DEVIATION(self,  Access.RW,  0x00040000,  18,  signed=False)

    class _PHI_E(Register):

        class _PHI_E(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_E", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PHI_E_OFFSET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_E_OFFSET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PHI_E", parent, access, address, signed)
            self.PHI_E         =  self._PHI_E(       self,  Access.R,   0x0000FFFF,  0,   signed=False)
            self.PHI_E_OFFSET  =  self._PHI_E_OFFSET(self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _A1(Register):

        class _A1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("A1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("A1", parent, access, address, signed)
            self.A1  =  self._A1(self,  Access.RW,  0x007FFFFF,  0,  signed=False)

    class _A2(Register):

        class _A2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("A2", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("A2", parent, access, address, signed)
            self.A2  =  self._A2(self,  Access.RW,  0x007FFFFF,  0,  signed=False)

    class _A_MAX(Register):

        class _A_MAX(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("A_MAX", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("A_MAX", parent, access, address, signed)
            self.A_MAX  =  self._A_MAX(self,  Access.RW,  0x007FFFFF,  0,  signed=False)

    class _D1(Register):

        class _D1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("D1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("D1", parent, access, address, signed)
            self.D1  =  self._D1(self,  Access.RW,  0x007FFFFF,  0,  signed=False)

    class _D2(Register):

        class _D2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("D2", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("D2", parent, access, address, signed)
            self.D2  =  self._D2(self,  Access.RW,  0x007FFFFF,  0,  signed=False)

    class _D_MAX(Register):

        class _D_MAX(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("D_MAX", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("D_MAX", parent, access, address, signed)
            self.D_MAX  =  self._D_MAX(self,  Access.RW,  0x007FFFFF,  0,  signed=False)

    class _V_START(Register):

        class _V_START(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("V_START", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("V_START", parent, access, address, signed)
            self.V_START  =  self._V_START(self,  Access.RW,  0x007FFFFF,  0,  signed=False)

    class _V1(Register):

        class _V1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("V1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("V1", parent, access, address, signed)
            self.V1  =  self._V1(self,  Access.RW,  0x07FFFFFF,  0,  signed=False)

    class _V2(Register):

        class _V2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("V2", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("V2", parent, access, address, signed)
            self.V2  =  self._V2(self,  Access.RW,  0x07FFFFFF,  0,  signed=False)

    class _V_STOP(Register):

        class _V_STOP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("V_STOP", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("V_STOP", parent, access, address, signed)
            self.V_STOP  =  self._V_STOP(self,  Access.RW,  0x007FFFFF,  0,  signed=False)

    class _V_MAX(Register):

        class _V_MAX(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("V_MAX", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("V_MAX", parent, access, address, signed)
            self.V_MAX  =  self._V_MAX(self,  Access.RW,  0x07FFFFFF,  0,  signed=False)

    class _ACCELERATION(Register):

        class _ACCELERATION(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ACCELERATION", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("ACCELERATION", parent, access, address, signed)
            self.ACCELERATION  =  self._ACCELERATION(self,  Access.R,  0x00FFFFFF,  0,  signed=True)

    class _VELOCITY(Register):

        class _VELOCITY(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VELOCITY", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VELOCITY", parent, access, address, signed)
            self.VELOCITY  =  self._VELOCITY(self,  Access.R,  0x0FFFFFFF,  0,  signed=True)

    class _POSITION(Register):

        class _POSITION(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POSITION", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("POSITION", parent, access, address, signed)
            self.POSITION  =  self._POSITION(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _POSITION_LATCH(Register):

        class _POSITION_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POSITION_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("POSITION_LATCH", parent, access, address, signed)
            self.POSITION_LATCH  =  self._POSITION_LATCH(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _POSITION_ACTUAL_LATCH(Register):

        class _POSITION_ACTUAL_LATCH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POSITION_ACTUAL_LATCH", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("POSITION_ACTUAL_LATCH", parent, access, address, signed)
            self.POSITION_ACTUAL_LATCH  =  self._POSITION_ACTUAL_LATCH(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _STATUS(Register):

        class _STATUS_RAMP_REF_L(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STATUS_RAMP_REF_L", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STATUS_RAMP_REF_R(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STATUS_RAMP_REF_R", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STATUS_RAMP_REF_H(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STATUS_RAMP_REF_H", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EVENT_REF_L(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EVENT_REF_L", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EVENT_REF_R(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EVENT_REF_R", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EVENT_REF_H(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EVENT_REF_H", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VELOCITY_REACHED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VELOCITY_REACHED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POSITION_REACHED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POSITION_REACHED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _V_ZERO(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("V_ZERO", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _T_ZEROWAIT_ACTIVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("T_ZEROWAIT_ACTIVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STALL_IN_VEL_ERR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STALL_IN_VEL_ERR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STALL_IN_POS_ERR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STALL_IN_POS_ERR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("STATUS", parent, access, address, signed)
            self.STATUS_RAMP_REF_L  =  self._STATUS_RAMP_REF_L(self,  Access.R,  0x00000001,  0,   signed=False)
            self.STATUS_RAMP_REF_R  =  self._STATUS_RAMP_REF_R(self,  Access.R,  0x00000002,  1,   signed=False)
            self.STATUS_RAMP_REF_H  =  self._STATUS_RAMP_REF_H(self,  Access.R,  0x00000004,  2,   signed=False)
            self.EVENT_REF_L        =  self._EVENT_REF_L(      self,  Access.R,  0x00000040,  6,   signed=False)
            self.EVENT_REF_R        =  self._EVENT_REF_R(      self,  Access.R,  0x00000080,  7,   signed=False)
            self.EVENT_REF_H        =  self._EVENT_REF_H(      self,  Access.R,  0x00000100,  8,   signed=False)
            self.VELOCITY_REACHED   =  self._VELOCITY_REACHED( self,  Access.R,  0x00000800,  11,  signed=False)
            self.POSITION_REACHED   =  self._POSITION_REACHED( self,  Access.R,  0x00001000,  12,  signed=False)
            self.V_ZERO             =  self._V_ZERO(           self,  Access.R,  0x00002000,  13,  signed=False)
            self.T_ZEROWAIT_ACTIVE  =  self._T_ZEROWAIT_ACTIVE(self,  Access.R,  0x00004000,  14,  signed=False)
            self.STALL_IN_VEL_ERR   =  self._STALL_IN_VEL_ERR( self,  Access.R,  0x00010000,  16,  signed=False)
            self.STALL_IN_POS_ERR   =  self._STALL_IN_POS_ERR( self,  Access.R,  0x00020000,  17,  signed=False)

    class _EVENTS(Register):

        class _POS_REACHED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POS_REACHED", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STOP_STALL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STOP_STALL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SECOND_MOVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SECOND_MOVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LATCH_REF_H(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LATCH_REF_H", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LATCH_REF_L(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LATCH_REF_L", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LATCH_REF_R(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LATCH_REF_R", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("EVENTS", parent, access, address, signed)
            self.POS_REACHED  =  self._POS_REACHED(self,  Access.RWC,  0x00000001,  0,  signed=False)
            self.STOP_STALL   =  self._STOP_STALL( self,  Access.RWC,  0x00000002,  1,  signed=False)
            self.SECOND_MOVE  =  self._SECOND_MOVE(self,  Access.RWC,  0x00000004,  2,  signed=False)
            self.LATCH_REF_H  =  self._LATCH_REF_H(self,  Access.RWC,  0x00000008,  3,  signed=False)
            self.LATCH_REF_L  =  self._LATCH_REF_L(self,  Access.RWC,  0x00000010,  4,  signed=False)
            self.LATCH_REF_R  =  self._LATCH_REF_R(self,  Access.RWC,  0x00000020,  5,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("RAMPER", channel, block, width)
        self.TIME_CONFIG            =  self._TIME_CONFIG(          self,  Access.RW,   0x01C0,  False)
        self.SWITCH_MODE            =  self._SWITCH_MODE(          self,  Access.RW,   0x01C1,  False)
        self.PHI_E                  =  self._PHI_E(                self,  Access.RW,   0x01C3,  False)
        self.A1                     =  self._A1(                   self,  Access.RW,   0x01C4,  False)
        self.A2                     =  self._A2(                   self,  Access.RW,   0x01C5,  False)
        self.A_MAX                  =  self._A_MAX(                self,  Access.RW,   0x01C6,  False)
        self.D1                     =  self._D1(                   self,  Access.RW,   0x01C7,  False)
        self.D2                     =  self._D2(                   self,  Access.RW,   0x01C8,  False)
        self.D_MAX                  =  self._D_MAX(                self,  Access.RW,   0x01C9,  False)
        self.V_START                =  self._V_START(              self,  Access.RW,   0x01CA,  False)
        self.V1                     =  self._V1(                   self,  Access.RW,   0x01CB,  False)
        self.V2                     =  self._V2(                   self,  Access.RW,   0x01CC,  False)
        self.V_STOP                 =  self._V_STOP(               self,  Access.RW,   0x01CD,  False)
        self.V_MAX                  =  self._V_MAX(                self,  Access.RW,   0x01CE,  False)
        self.ACCELERATION           =  self._ACCELERATION(         self,  Access.R,    0x01CF,  True)
        self.VELOCITY               =  self._VELOCITY(             self,  Access.R,    0x01D0,  True)
        self.POSITION               =  self._POSITION(             self,  Access.RW,   0x01D1,  True)
        self.POSITION_LATCH         =  self._POSITION_LATCH(       self,  Access.R,    0x01D2,  True)
        self.POSITION_ACTUAL_LATCH  =  self._POSITION_ACTUAL_LATCH(self,  Access.R,    0x01D3,  True)
        self.STATUS                 =  self._STATUS(               self,  Access.R,    0x01D4,  False)
        self.EVENTS                 =  self._EVENTS(               self,  Access.RWC,  0x01D5,  False)

class _EXT_CTRL(RegisterGroup):

    class _VOLTAGE(Register):

        class _UD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UQ(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UQ", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VOLTAGE", parent, access, address, signed)
            self.UD  =  self._UD(self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.UQ  =  self._UQ(self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _PWM_V_U(Register):

        class _PWM_U(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_U", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWM_V(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_V", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PWM_V_U", parent, access, address, signed)
            self.PWM_U  =  self._PWM_U(self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.PWM_V  =  self._PWM_V(self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _PWM_W(Register):

        class _PWM_W(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWM_W", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PWM_W", parent, access, address, signed)
            self.PWM_W  =  self._PWM_W(self,  Access.RW,  0x0000FFFF,  0,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("EXT_CTRL", channel, block, width)
        self.VOLTAGE  =  self._VOLTAGE(self,  Access.RW,  0x0200,  False)
        self.PWM_V_U  =  self._PWM_V_U(self,  Access.RW,  0x0202,  False)
        self.PWM_W    =  self._PWM_W(  self,  Access.RW,  0x0203,  False)

class _FEEDBACK(RegisterGroup):

    class _CONF_CH_A(Register):

        class _CPR_INV_A(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CPR_INV_A", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SRC_SEL_A(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ABN_1        =  Option(0,  parent,  "ABN_1")
                    self.ABN_1_FREE   =  Option(1,  parent,  "ABN_1_FREE")
                    self.ABN_2        =  Option(2,  parent,  "ABN_2")
                    self.ABN_2_FREE   =  Option(3,  parent,  "ABN_2_FREE")
                    self.ANALOG_HALL  =  Option(4,  parent,  "ANALOG_HALL")
                    self.HALL         =  Option(5,  parent,  "HALL")
                    self.HALL_COUNT   =  Option(6,  parent,  "HALL_COUNT")
                    self.PHI_EXT_A    =  Option(7,  parent,  "PHI_EXT_A")
                    self.PHI_EXT_B    =  Option(8,  parent,  "PHI_EXT_B")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SRC_SEL_A", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        def __init__(self, parent, access, address, signed):
            super().__init__("CONF_CH_A", parent, access, address, signed)
            self.CPR_INV_A  =  self._CPR_INV_A(self,  Access.RW,  0x00FFFFFF,  0,   signed=False)
            self.SRC_SEL_A  =  self._SRC_SEL_A(self,  Access.RW,  0x0F000000,  24,  signed=False)

    class _CONF_CH_B(Register):

        class _CPR_INV_B(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CPR_INV_B", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SRC_SEL_B(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ABN_1        =  Option(0,  parent,  "ABN_1")
                    self.ABN_1_FREE   =  Option(1,  parent,  "ABN_1_FREE")
                    self.ABN_2        =  Option(2,  parent,  "ABN_2")
                    self.ABN_2_FREE   =  Option(3,  parent,  "ABN_2_FREE")
                    self.ANALOG_HALL  =  Option(4,  parent,  "ANALOG_HALL")
                    self.HALL         =  Option(5,  parent,  "HALL")
                    self.HALL_COUNT   =  Option(6,  parent,  "HALL_COUNT")
                    self.PHI_EXT_1    =  Option(7,  parent,  "PHI_EXT_1")
                    self.PHI_EXT_2    =  Option(8,  parent,  "PHI_EXT_2")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SRC_SEL_B", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        def __init__(self, parent, access, address, signed):
            super().__init__("CONF_CH_B", parent, access, address, signed)
            self.CPR_INV_B  =  self._CPR_INV_B(self,  Access.RW,  0x00FFFFFF,  0,   signed=False)
            self.SRC_SEL_B  =  self._SRC_SEL_B(self,  Access.RW,  0x0F000000,  24,  signed=False)

    class _PHI_E_OFFSET(Register):

        class _PHI_E_OFFSET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_E_OFFSET", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PHI_E_OFFSET", parent, access, address, signed)
            self.PHI_E_OFFSET  =  self._PHI_E_OFFSET(self,  Access.RW,  0x0000FFFF,  0,  signed=False)

    class _LUT(Register):

        class _SPLIT_MODE_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SPLIT_MODE_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LOOKUP_EN_A(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LOOKUP_EN_A", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LOOKUP_EN_B(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LOOKUP_EN_B", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LOOKUP_GAIN_A(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.GAIN1   =  Option(0,  parent,  "GAIN1")
                    self.GAIN2   =  Option(1,  parent,  "GAIN2")
                    self.GAIN4   =  Option(2,  parent,  "GAIN4")
                    self.GAIN8   =  Option(3,  parent,  "GAIN8")
                    self.GAIN16  =  Option(4,  parent,  "GAIN16")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LOOKUP_GAIN_A", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _LOOKUP_GAIN_B(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.GAIN1   =  Option(0,  parent,  "GAIN1")
                    self.GAIN2   =  Option(1,  parent,  "GAIN2")
                    self.GAIN4   =  Option(2,  parent,  "GAIN4")
                    self.GAIN8   =  Option(3,  parent,  "GAIN8")
                    self.GAIN16  =  Option(4,  parent,  "GAIN16")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LOOKUP_GAIN_B", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _ADDR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADDR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RDATA(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RDATA", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("LUT", parent, access, address, signed)
            self.SPLIT_MODE_EN  =  self._SPLIT_MODE_EN(self,  Access.RW,  0x00000001,  0,   signed=False)
            self.LOOKUP_EN_A    =  self._LOOKUP_EN_A(  self,  Access.RW,  0x00000002,  1,   signed=False)
            self.LOOKUP_EN_B    =  self._LOOKUP_EN_B(  self,  Access.RW,  0x00000004,  2,   signed=False)
            self.LOOKUP_GAIN_A  =  self._LOOKUP_GAIN_A(self,  Access.RW,  0x00000700,  8,   signed=False)
            self.LOOKUP_GAIN_B  =  self._LOOKUP_GAIN_B(self,  Access.RW,  0x00007000,  12,  signed=False)
            self.ADDR           =  self._ADDR(         self,  Access.RW,  0x00FF0000,  16,  signed=False)
            self.RDATA          =  self._RDATA(        self,  Access.R,   0xFF000000,  24,  signed=True)

    class _V_METER(Register):

        class _VEL_SYNC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VEL_SYNC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VEL_SAMPLING(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VEL_SAMPLING", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VEL_SCALING(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VEL_SCALING", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("V_METER", parent, access, address, signed)
            self.VEL_SYNC      =  self._VEL_SYNC(    self,  Access.RW,  0x00000001,  0,  signed=False)
            self.VEL_SAMPLING  =  self._VEL_SAMPLING(self,  Access.RW,  0x000000FE,  1,  signed=False)
            self.VEL_SCALING   =  self._VEL_SCALING( self,  Access.RW,  0x00FFFF00,  8,  signed=False)

    class _SV_METER(Register):

        class _POS_DEV_MIN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POS_DEV_MIN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POS_DEV_TIMER(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POS_DEV_TIMER", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("SV_METER", parent, access, address, signed)
            self.POS_DEV_MIN    =  self._POS_DEV_MIN(  self,  Access.RW,  0x00007FFF,  0,   signed=False)
            self.POS_DEV_TIMER  =  self._POS_DEV_TIMER(self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _SV_METER_FILTER(Register):

        class _FILTER_WIDTH(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FILTER_WIDTH", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("SV_METER_FILTER", parent, access, address, signed)
            self.FILTER_WIDTH  =  self._FILTER_WIDTH(self,  Access.RW,  0x00000007,  0,  signed=False)

    class _PHI_CONVERTED(Register):

        class _PHI_CONVERTED_A(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_CONVERTED_A", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PHI_CONVERTED_B(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_CONVERTED_B", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PHI_CONVERTED", parent, access, address, signed)
            self.PHI_CONVERTED_A  =  self._PHI_CONVERTED_A(self,  Access.R,  0x0000FFFF,  0,   signed=False)
            self.PHI_CONVERTED_B  =  self._PHI_CONVERTED_B(self,  Access.R,  0xFFFF0000,  16,  signed=False)

    class _CH_A(Register):

        class _PHI_LOOKUP_A(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_LOOKUP_A", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PHI_EXPLT_AB(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_EXPLT_AB", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("CH_A", parent, access, address, signed)
            self.PHI_LOOKUP_A  =  self._PHI_LOOKUP_A(self,  Access.R,  0x0000FFFF,  0,   signed=False)
            self.PHI_EXPLT_AB  =  self._PHI_EXPLT_AB(self,  Access.R,  0xFFFF0000,  16,  signed=False)

    class _CH_B(Register):

        class _PHI_LOOKUP_B(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_LOOKUP_B", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("CH_B", parent, access, address, signed)
            self.PHI_LOOKUP_B  =  self._PHI_LOOKUP_B(self,  Access.R,  0x0000FFFF,  0,  signed=False)

    class _VELOCITY_SCALED(Register):

        class _VEL_SCALED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VEL_SCALED", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VELOCITY_SCALED", parent, access, address, signed)
            self.VEL_SCALED  =  self._VEL_SCALED(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _SVM_FILTERED(Register):

        class _SLOW_VEL_FILTERED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SLOW_VEL_FILTERED", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("SVM_FILTERED", parent, access, address, signed)
            self.SLOW_VEL_FILTERED  =  self._SLOW_VEL_FILTERED(self,  Access.R,  0xFFFFFFFF,  0,  signed=True)

    class _LUT_WDATA(Register):

        class _WDATA(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("WDATA", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("LUT_WDATA", parent, access, address, signed)
            self.WDATA  =  self._WDATA(self,  Access.RW,  0xFFFFFFFF,  0,  signed=False)

    class _PHI_EXT_A(Register):

        class _PHI_EXT_A(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_EXT_A", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PHI_EXT_A", parent, access, address, signed)
            self.PHI_EXT_A  =  self._PHI_EXT_A(self,  Access.RW,  0x00FFFFFF,  0,  signed=False)

    class _PHI_EXT_B(Register):

        class _PHI_EXT_B(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_EXT_B", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PHI_EXT_B", parent, access, address, signed)
            self.PHI_EXT_B  =  self._PHI_EXT_B(self,  Access.RW,  0x00FFFFFF,  0,  signed=False)

    class _VELOCITY_EXT(Register):

        class _VEL_EXT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VEL_EXT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VELOCITY_EXT", parent, access, address, signed)
            self.VEL_EXT  =  self._VEL_EXT(self,  Access.RW,  0xFFFFFFFF,  0,  signed=True)

    class _OUTPUT_CONF(Register):

        class _PHI_E_MUL_FACTOR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_E_MUL_FACTOR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PHI_E_SRC(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.LOOKUP_A  =  Option(0,  parent,  "LOOKUP_A")
                    self.LOOKUP_B  =  Option(1,  parent,  "LOOKUP_B")
                    self.EXT_A     =  Option(2,  parent,  "EXT_A")
                    self.EXT_B     =  Option(3,  parent,  "EXT_B")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_E_SRC", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _POSITION_SRC(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.LOOKUP_A  =  Option(0,  parent,  "LOOKUP_A")
                    self.LOOKUP_B  =  Option(1,  parent,  "LOOKUP_B")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POSITION_SRC", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _VEL_SRC(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.LOOKUP_A  =  Option(0,  parent,  "LOOKUP_A")
                    self.LOOKUP_B  =  Option(1,  parent,  "LOOKUP_B")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VEL_SRC", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _VEL_OUTPUT_SELECT(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.VEL_METER       =  Option(0,  parent,  "VEL_METER")
                    self.SLOW_VEL_METER  =  Option(1,  parent,  "SLOW_VEL_METER")
                    self.EXTERNAL        =  Option(2,  parent,  "EXTERNAL")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VEL_OUTPUT_SELECT", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        def __init__(self, parent, access, address, signed):
            super().__init__("OUTPUT_CONF", parent, access, address, signed)
            self.PHI_E_MUL_FACTOR   =  self._PHI_E_MUL_FACTOR( self,  Access.RW,  0x000000FF,  0,   signed=False)
            self.PHI_E_SRC          =  self._PHI_E_SRC(        self,  Access.RW,  0x00030000,  16,  signed=False)
            self.POSITION_SRC       =  self._POSITION_SRC(     self,  Access.RW,  0x00100000,  20,  signed=False)
            self.VEL_SRC            =  self._VEL_SRC(          self,  Access.RW,  0x00200000,  21,  signed=False)
            self.VEL_OUTPUT_SELECT  =  self._VEL_OUTPUT_SELECT(self,  Access.RW,  0x00C00000,  22,  signed=False)

    class _PHI_E(Register):

        class _PHI_E_FOC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_E_FOC", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PHI_E", parent, access, address, signed)
            self.PHI_E_FOC  =  self._PHI_E_FOC(self,  Access.R,  0x0000FFFF,  0,  signed=False)

    class _PHI_DIFF_LIMIT(Register):

        class _PHI_DIFF_LIMIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PHI_DIFF_LIMIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PHI_DIFF_LIMIT", parent, access, address, signed)
            self.PHI_DIFF_LIMIT  =  self._PHI_DIFF_LIMIT(self,  Access.RW,  0x0000FFFF,  0,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("FEEDBACK", channel, block, width)
        self.CONF_CH_A        =  self._CONF_CH_A(      self,  Access.RW,  0x0240,  False)
        self.CONF_CH_B        =  self._CONF_CH_B(      self,  Access.RW,  0x0241,  False)
        self.PHI_E_OFFSET     =  self._PHI_E_OFFSET(   self,  Access.RW,  0x0242,  False)
        self.LUT              =  self._LUT(            self,  Access.RW,  0x0243,  False)
        self.V_METER          =  self._V_METER(        self,  Access.RW,  0x0244,  False)
        self.SV_METER         =  self._SV_METER(       self,  Access.RW,  0x0245,  False)
        self.SV_METER_FILTER  =  self._SV_METER_FILTER(self,  Access.RW,  0x0246,  False)
        self.PHI_CONVERTED    =  self._PHI_CONVERTED(  self,  Access.R,   0x0247,  False)
        self.CH_A             =  self._CH_A(           self,  Access.R,   0x0248,  False)
        self.CH_B             =  self._CH_B(           self,  Access.R,   0x0249,  False)
        self.VELOCITY_SCALED  =  self._VELOCITY_SCALED(self,  Access.R,   0x024A,  True)
        self.SVM_FILTERED     =  self._SVM_FILTERED(   self,  Access.R,   0x024B,  True)
        self.LUT_WDATA        =  self._LUT_WDATA(      self,  Access.RW,  0x024C,  False)
        self.PHI_EXT_A        =  self._PHI_EXT_A(      self,  Access.RW,  0x024D,  False)
        self.PHI_EXT_B        =  self._PHI_EXT_B(      self,  Access.RW,  0x024E,  False)
        self.VELOCITY_EXT     =  self._VELOCITY_EXT(   self,  Access.RW,  0x024F,  True)
        self.OUTPUT_CONF      =  self._OUTPUT_CONF(    self,  Access.RW,  0x0250,  False)
        self.PHI_E            =  self._PHI_E(          self,  Access.R,   0x0251,  False)
        self.PHI_DIFF_LIMIT   =  self._PHI_DIFF_LIMIT( self,  Access.RW,  0x0252,  False)

class _ABN(RegisterGroup):

    class _CONFIG(Register):

        class _COMBINED_N(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ONLY_N  =  Option(0,  parent,  "ONLY_N")
                    self.ALL     =  Option(1,  parent,  "ALL")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COMBINED_N", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _CLN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.OFF  =  Option(0,  parent,  "OFF")
                    self.ON   =  Option(1,  parent,  "ON")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _INV_DIR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_DIR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CPR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CPR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("CONFIG", parent, access, address, signed)
            self.COMBINED_N  =  self._COMBINED_N(self,  Access.RW,  0x00000001,  0,  signed=False)
            self.CLN         =  self._CLN(       self,  Access.RW,  0x00000002,  1,  signed=False)
            self.INV_DIR     =  self._INV_DIR(   self,  Access.RW,  0x00000008,  3,  signed=False)
            self.CPR         =  self._CPR(       self,  Access.RW,  0xFFFFFF00,  8,  signed=False)

    class _COUNT(Register):

        class _COUNT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COUNT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("COUNT", parent, access, address, signed)
            self.COUNT  =  self._COUNT(self,  Access.RW,  0x00FFFFFF,  0,  signed=False)

    class _COUNT_N_CAPTURE(Register):

        class _COUNT_N_CAPTURE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COUNT_N_CAPTURE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("COUNT_N_CAPTURE", parent, access, address, signed)
            self.COUNT_N_CAPTURE  =  self._COUNT_N_CAPTURE(self,  Access.R,  0x00FFFFFF,  0,  signed=False)

    class _COUNT_N_WRITE(Register):

        class _COUNT_N_WRITE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COUNT_N_WRITE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("COUNT_N_WRITE", parent, access, address, signed)
            self.COUNT_N_WRITE  =  self._COUNT_N_WRITE(self,  Access.RW,  0x00FFFFFF,  0,  signed=False)

    class _EVENTS(Register):

        class _ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _N_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("N_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("EVENTS", parent, access, address, signed)
            self.ERROR    =  self._ERROR(  self,  Access.RWC,  0x00000001,  0,  signed=False)
            self.N_EVENT  =  self._N_EVENT(self,  Access.RWC,  0x00000002,  1,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("ABN", channel, block, width)
        self.CONFIG           =  self._CONFIG(         self,  Access.RW,   0x0280,  False)
        self.COUNT            =  self._COUNT(          self,  Access.RW,   0x0281,  False)
        self.COUNT_N_CAPTURE  =  self._COUNT_N_CAPTURE(self,  Access.R,    0x0282,  False)
        self.COUNT_N_WRITE    =  self._COUNT_N_WRITE(  self,  Access.RW,   0x0283,  False)
        self.EVENTS           =  self._EVENTS(         self,  Access.RWC,  0x0284,  False)

class _ABN2(RegisterGroup):

    class _CONFIG(Register):

        class _COMBINED_N(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ONLY_N  =  Option(0,  parent,  "ONLY_N")
                    self.ALL     =  Option(1,  parent,  "ALL")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COMBINED_N", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _CLN(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.OFF  =  Option(0,  parent,  "OFF")
                    self.ON   =  Option(1,  parent,  "ON")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLN", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _INV_DIR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("INV_DIR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CPR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CPR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("CONFIG", parent, access, address, signed)
            self.COMBINED_N  =  self._COMBINED_N(self,  Access.RW,  0x00000001,  0,  signed=False)
            self.CLN         =  self._CLN(       self,  Access.RW,  0x00000002,  1,  signed=False)
            self.INV_DIR     =  self._INV_DIR(   self,  Access.RW,  0x00000008,  3,  signed=False)
            self.CPR         =  self._CPR(       self,  Access.RW,  0xFFFFFF00,  8,  signed=False)

    class _COUNT(Register):

        class _COUNT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COUNT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("COUNT", parent, access, address, signed)
            self.COUNT  =  self._COUNT(self,  Access.RW,  0x00FFFFFF,  0,  signed=False)

    class _COUNT_N_CAPTURE(Register):

        class _COUNT_N_CAPTURE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COUNT_N_CAPTURE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("COUNT_N_CAPTURE", parent, access, address, signed)
            self.COUNT_N_CAPTURE  =  self._COUNT_N_CAPTURE(self,  Access.R,  0x00FFFFFF,  0,  signed=False)

    class _COUNT_N_WRITE(Register):

        class _COUNT_N_WRITE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COUNT_N_WRITE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("COUNT_N_WRITE", parent, access, address, signed)
            self.COUNT_N_WRITE  =  self._COUNT_N_WRITE(self,  Access.RW,  0x00FFFFFF,  0,  signed=False)

    class _EVENTS(Register):

        class _ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _N_EVENT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("N_EVENT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("EVENTS", parent, access, address, signed)
            self.ERROR    =  self._ERROR(  self,  Access.RWC,  0x00000001,  0,  signed=False)
            self.N_EVENT  =  self._N_EVENT(self,  Access.RWC,  0x00000002,  1,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("ABN2", channel, block, width)
        self.CONFIG           =  self._CONFIG(         self,  Access.RW,   0x02C0,  False)
        self.COUNT            =  self._COUNT(          self,  Access.RW,   0x02C1,  False)
        self.COUNT_N_CAPTURE  =  self._COUNT_N_CAPTURE(self,  Access.R,    0x02C2,  False)
        self.COUNT_N_WRITE    =  self._COUNT_N_WRITE(  self,  Access.RW,   0x02C3,  False)
        self.EVENTS           =  self._EVENTS(         self,  Access.RWC,  0x02C4,  False)

class _HALL(RegisterGroup):

    class _CONFIG(Register):

        class _HALL_MAP(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.UVW  =  Option(0,  parent,  "UVW")
                    self.UWV  =  Option(1,  parent,  "UWV")
                    self.VUW  =  Option(2,  parent,  "VUW")
                    self.WUV  =  Option(3,  parent,  "WUV")
                    self.VWU  =  Option(4,  parent,  "VWU")
                    self.WVU  =  Option(5,  parent,  "WVU")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_MAP", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _ANA_HALL_MAP(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.ANA_UVW  =  Option(0,  parent,  "ANA_UVW")
                    self.ANA_UWV  =  Option(1,  parent,  "ANA_UWV")
                    self.ANA_VUW  =  Option(2,  parent,  "ANA_VUW")
                    self.ANA_WUV  =  Option(3,  parent,  "ANA_WUV")
                    self.ANA_VWU  =  Option(4,  parent,  "ANA_VWU")
                    self.ANA_WVU  =  Option(5,  parent,  "ANA_WVU")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ANA_HALL_MAP", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        def __init__(self, parent, access, address, signed):
            super().__init__("CONFIG", parent, access, address, signed)
            self.HALL_MAP      =  self._HALL_MAP(    self,  Access.RW,  0x00000007,  0,  signed=False)
            self.ANA_HALL_MAP  =  self._ANA_HALL_MAP(self,  Access.RW,  0x00000070,  4,  signed=False)

    class _DIG_INFO(Register):

        class _COUNT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COUNT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("DIG_INFO", parent, access, address, signed)
            self.COUNT  =  self._COUNT(self,  Access.R,  0x00000007,  0,  signed=False)

    class _ANA_INFO(Register):

        class _THRESHOLD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("THRESHOLD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _XY_UVW(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.XY   =  Option(0,  parent,  "XY")
                    self.UVW  =  Option(1,  parent,  "UVW")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("XY_UVW", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PULSE_EDGE(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.RISING   =  Option(0,  parent,  "RISING")
                    self.FALLING  =  Option(1,  parent,  "FALLING")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PULSE_EDGE", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _PULSE_POL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PULSE_POL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _MULTITURN_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("MULTITURN_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _USE_N_PULSE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("USE_N_PULSE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PULSE_OUT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PULSE_OUT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_CLIPPED(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CLIPPED", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("ANA_INFO", parent, access, address, signed)
            self.THRESHOLD     =  self._THRESHOLD(   self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.XY_UVW        =  self._XY_UVW(      self,  Access.RW,  0x00010000,  16,  signed=False)
            self.PULSE_EDGE    =  self._PULSE_EDGE(  self,  Access.RW,  0x00020000,  17,  signed=False)
            self.PULSE_POL     =  self._PULSE_POL(   self,  Access.RW,  0x00040000,  18,  signed=False)
            self.MULTITURN_EN  =  self._MULTITURN_EN(self,  Access.RW,  0x00080000,  19,  signed=False)
            self.USE_N_PULSE   =  self._USE_N_PULSE( self,  Access.RW,  0x00100000,  20,  signed=False)
            self.PULSE_OUT     =  self._PULSE_OUT(   self,  Access.R,   0x00200000,  21,  signed=False)
            self.ADC_CLIPPED   =  self._ADC_CLIPPED( self,  Access.R,   0x00400000,  22,  signed=False)

    class _UX(Register):

        class _UX_OFFSET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UX_OFFSET", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UX_SCALE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UX_SCALE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("UX", parent, access, address, signed)
            self.UX_OFFSET  =  self._UX_OFFSET(self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.UX_SCALE   =  self._UX_SCALE( self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _VN(Register):

        class _VN_OFFSET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VN_OFFSET", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VN_SCALE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VN_SCALE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VN", parent, access, address, signed)
            self.VN_OFFSET  =  self._VN_OFFSET(self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.VN_SCALE   =  self._VN_SCALE( self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _WY(Register):

        class _WY_OFFSET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("WY_OFFSET", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _WY_SCALE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("WY_SCALE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("WY", parent, access, address, signed)
            self.WY_OFFSET  =  self._WY_OFFSET(self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.WY_SCALE   =  self._WY_SCALE( self,  Access.RW,  0xFFFF0000,  16,  signed=False)

    class _UX_OUT(Register):

        class _UX_OUT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UX_OUT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("UX_OUT", parent, access, address, signed)
            self.UX_OUT  =  self._UX_OUT(self,  Access.R,  0x0000FFFF,  0,  signed=True)

    class _VN_OUT(Register):

        class _VN_OUT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VN_OUT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("VN_OUT", parent, access, address, signed)
            self.VN_OUT  =  self._VN_OUT(self,  Access.R,  0x0000FFFF,  0,  signed=True)

    class _WY_OUT(Register):

        class _WY_OUT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("WY_OUT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("WY_OUT", parent, access, address, signed)
            self.WY_OUT  =  self._WY_OUT(self,  Access.R,  0x0000FFFF,  0,  signed=True)

    class _ANA_ENC(Register):

        class _ANA_ENC_POS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ANA_ENC_POS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ANA_ENC_PHI(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ANA_ENC_PHI", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("ANA_ENC", parent, access, address, signed)
            self.ANA_ENC_POS  =  self._ANA_ENC_POS(self,  Access.R,  0x0000FFFF,  0,   signed=False)
            self.ANA_ENC_PHI  =  self._ANA_ENC_PHI(self,  Access.R,  0xFFFF0000,  16,  signed=False)

    class _DIG_EVENTS(Register):

        class _ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("DIG_EVENTS", parent, access, address, signed)
            self.ERROR  =  self._ERROR(self,  Access.RWC,  0x00000001,  0,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("HALL", channel, block, width)
        self.CONFIG      =  self._CONFIG(    self,  Access.RW,   0x0300,  False)
        self.DIG_INFO    =  self._DIG_INFO(  self,  Access.R,    0x0301,  False)
        self.ANA_INFO    =  self._ANA_INFO(  self,  Access.RW,   0x0302,  False)
        self.UX          =  self._UX(        self,  Access.RW,   0x0303,  False)
        self.VN          =  self._VN(        self,  Access.RW,   0x0304,  False)
        self.WY          =  self._WY(        self,  Access.RW,   0x0305,  False)
        self.UX_OUT      =  self._UX_OUT(    self,  Access.R,    0x0306,  True)
        self.VN_OUT      =  self._VN_OUT(    self,  Access.R,    0x0307,  True)
        self.WY_OUT      =  self._WY_OUT(    self,  Access.R,    0x0308,  True)
        self.ANA_ENC     =  self._ANA_ENC(   self,  Access.R,    0x0309,  False)
        self.DIG_EVENTS  =  self._DIG_EVENTS(self,  Access.RWC,  0x030A,  False)

class _UART(RegisterGroup):

    class _CONTROL(Register):

        class _MANTISSA_LIMIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("MANTISSA_LIMIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TIMEOUT_PRE_DIVIDER_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TIMEOUT_PRE_DIVIDER_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AUTOBAUD_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AUTOBAUD_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _FILTER_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FILTER_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _NORMAL_CRC_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("NORMAL_CRC_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RTMI_CRC_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RTMI_CRC_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RTMI_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RTMI_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _DOWNSAMPLE_RATE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("DOWNSAMPLE_RATE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("CONTROL", parent, access, address, signed)
            self.MANTISSA_LIMIT          =  self._MANTISSA_LIMIT(        self,  Access.RW,  0x00001FFF,  0,   signed=False)
            self.TIMEOUT_PRE_DIVIDER_EN  =  self._TIMEOUT_PRE_DIVIDER_EN(self,  Access.RW,  0x00010000,  16,  signed=False)
            self.AUTOBAUD_EN             =  self._AUTOBAUD_EN(           self,  Access.RW,  0x00040000,  18,  signed=False)
            self.FILTER_EN               =  self._FILTER_EN(             self,  Access.RW,  0x00080000,  19,  signed=False)
            self.NORMAL_CRC_EN           =  self._NORMAL_CRC_EN(         self,  Access.RW,  0x00100000,  20,  signed=False)
            self.RTMI_CRC_EN             =  self._RTMI_CRC_EN(           self,  Access.RW,  0x00200000,  21,  signed=False)
            self.RTMI_EN                 =  self._RTMI_EN(               self,  Access.RW,  0x00400000,  22,  signed=False)
            self.DOWNSAMPLE_RATE         =  self._DOWNSAMPLE_RATE(       self,  Access.RW,  0xFF000000,  24,  signed=False)

    class _TIMEOUT(Register):

        class _LIMIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LIMIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _COUNTER(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COUNTER", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TIMEOUT", parent, access, address, signed)
            self.LIMIT    =  self._LIMIT(  self,  Access.RW,  0x0000FFFF,  0,   signed=False)
            self.COUNTER  =  self._COUNTER(self,  Access.R,   0xFFFF0000,  16,  signed=False)

    class _STATUS(Register):

        class _RX_ACTIVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RX_ACTIVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TX_ACTIVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TX_ACTIVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _AUTOBAUD_VALID(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AUTOBAUD_VALID", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("STATUS", parent, access, address, signed)
            self.RX_ACTIVE       =  self._RX_ACTIVE(     self,  Access.R,   0x00000001,  0,  signed=False)
            self.TX_ACTIVE       =  self._TX_ACTIVE(     self,  Access.R,   0x00000004,  2,  signed=False)
            self.AUTOBAUD_VALID  =  self._AUTOBAUD_VALID(self,  Access.RW,  0x00000010,  4,  signed=False)

    class _EVENTS(Register):

        class _AUTOBAUD_ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("AUTOBAUD_ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _NOISY_DATA(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("NOISY_DATA", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RTMI_INTERRUPT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RTMI_INTERRUPT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RX_IDLE_TIMEOUT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RX_IDLE_TIMEOUT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _START_BIT_ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("START_BIT_ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STOP_BIT_ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STOP_BIT_ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CRC_ERROR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CRC_ERROR", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("EVENTS", parent, access, address, signed)
            self.AUTOBAUD_ERROR   =  self._AUTOBAUD_ERROR( self,  Access.RWC,  0x00000001,  0,  signed=False)
            self.NOISY_DATA       =  self._NOISY_DATA(     self,  Access.RWC,  0x00000004,  2,  signed=False)
            self.RTMI_INTERRUPT   =  self._RTMI_INTERRUPT( self,  Access.RWC,  0x00000008,  3,  signed=False)
            self.RX_IDLE_TIMEOUT  =  self._RX_IDLE_TIMEOUT(self,  Access.RWC,  0x00000010,  4,  signed=False)
            self.START_BIT_ERROR  =  self._START_BIT_ERROR(self,  Access.RWC,  0x00000020,  5,  signed=False)
            self.STOP_BIT_ERROR   =  self._STOP_BIT_ERROR( self,  Access.RWC,  0x00000040,  6,  signed=False)
            self.CRC_ERROR        =  self._CRC_ERROR(      self,  Access.RWC,  0x00000080,  7,  signed=False)

    class _RTMI_CH_0(Register):

        class _ADDRESS_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADDRESS_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENABLE_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENABLE_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RTMI_CH_0", parent, access, address, signed)
            self.ADDRESS_0  =  self._ADDRESS_0(self,  Access.RW,  0x000003FF,  0,   signed=False)
            self.ENABLE_0   =  self._ENABLE_0( self,  Access.RW,  0x00010000,  16,  signed=False)

    class _RTMI_CH_1(Register):

        class _ADDRESS_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADDRESS_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENABLE_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENABLE_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RTMI_CH_1", parent, access, address, signed)
            self.ADDRESS_1  =  self._ADDRESS_1(self,  Access.RW,  0x000003FF,  0,   signed=False)
            self.ENABLE_1   =  self._ENABLE_1( self,  Access.RW,  0x00010000,  16,  signed=False)

    class _RTMI_CH_2(Register):

        class _ADDRESS_2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADDRESS_2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENABLE_2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENABLE_2", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RTMI_CH_2", parent, access, address, signed)
            self.ADDRESS_2  =  self._ADDRESS_2(self,  Access.RW,  0x000003FF,  0,   signed=False)
            self.ENABLE_2   =  self._ENABLE_2( self,  Access.RW,  0x00010000,  16,  signed=False)

    class _RTMI_CH_3(Register):

        class _ADDRESS_3(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADDRESS_3", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENABLE_3(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENABLE_3", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RTMI_CH_3", parent, access, address, signed)
            self.ADDRESS_3  =  self._ADDRESS_3(self,  Access.RW,  0x000003FF,  0,   signed=False)
            self.ENABLE_3   =  self._ENABLE_3( self,  Access.RW,  0x00010000,  16,  signed=False)

    class _RTMI_CH_4(Register):

        class _ADDRESS_4(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADDRESS_4", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENABLE_4(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENABLE_4", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RTMI_CH_4", parent, access, address, signed)
            self.ADDRESS_4  =  self._ADDRESS_4(self,  Access.RW,  0x000003FF,  0,   signed=False)
            self.ENABLE_4   =  self._ENABLE_4( self,  Access.RW,  0x00010000,  16,  signed=False)

    class _RTMI_CH_5(Register):

        class _ADDRESS_5(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADDRESS_5", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENABLE_5(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENABLE_5", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RTMI_CH_5", parent, access, address, signed)
            self.ADDRESS_5  =  self._ADDRESS_5(self,  Access.RW,  0x000003FF,  0,   signed=False)
            self.ENABLE_5   =  self._ENABLE_5( self,  Access.RW,  0x00010000,  16,  signed=False)

    class _RTMI_CH_6(Register):

        class _ADDRESS_6(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADDRESS_6", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENABLE_6(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENABLE_6", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RTMI_CH_6", parent, access, address, signed)
            self.ADDRESS_6  =  self._ADDRESS_6(self,  Access.RW,  0x000003FF,  0,   signed=False)
            self.ENABLE_6   =  self._ENABLE_6( self,  Access.RW,  0x00010000,  16,  signed=False)

    class _RTMI_CH_7(Register):

        class _ADDRESS_7(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADDRESS_7", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENABLE_7(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENABLE_7", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RTMI_CH_7", parent, access, address, signed)
            self.ADDRESS_7  =  self._ADDRESS_7(self,  Access.RW,  0x000003FF,  0,   signed=False)
            self.ENABLE_7   =  self._ENABLE_7( self,  Access.RW,  0x00010000,  16,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("UART", channel, block, width)
        self.CONTROL    =  self._CONTROL(  self,  Access.RW,   0x0340,  False)
        self.TIMEOUT    =  self._TIMEOUT(  self,  Access.RW,   0x0341,  False)
        self.STATUS     =  self._STATUS(   self,  Access.RW,   0x0342,  False)
        self.EVENTS     =  self._EVENTS(   self,  Access.RWC,  0x0343,  False)
        self.RTMI_CH_0  =  self._RTMI_CH_0(self,  Access.RW,   0x0344,  False)
        self.RTMI_CH_1  =  self._RTMI_CH_1(self,  Access.RW,   0x0345,  False)
        self.RTMI_CH_2  =  self._RTMI_CH_2(self,  Access.RW,   0x0346,  False)
        self.RTMI_CH_3  =  self._RTMI_CH_3(self,  Access.RW,   0x0347,  False)
        self.RTMI_CH_4  =  self._RTMI_CH_4(self,  Access.RW,   0x0348,  False)
        self.RTMI_CH_5  =  self._RTMI_CH_5(self,  Access.RW,   0x0349,  False)
        self.RTMI_CH_6  =  self._RTMI_CH_6(self,  Access.RW,   0x034A,  False)
        self.RTMI_CH_7  =  self._RTMI_CH_7(self,  Access.RW,   0x034B,  False)

class _IO_CONTROLLER(RegisterGroup):

    class _CONTROL(Register):

        class _RESET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RESET", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _RD_EEPROM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RD_EEPROM", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CONTROL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CONTROL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("CONTROL", parent, access, address, signed)
            self.RESET      =  self._RESET(    self,  Access.RW,  0x00000001,  0,  signed=False)
            self.RD_EEPROM  =  self._RD_EEPROM(self,  Access.RW,  0x00000002,  1,  signed=False)
            self.CONTROL    =  self._CONTROL(  self,  Access.RW,  0xFFFFFFFC,  2,  signed=False)

    class _COMMAND(Register):

        class _COMMAND(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("COMMAND", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("COMMAND", parent, access, address, signed)
            self.COMMAND  =  self._COMMAND(self,  Access.RW,  0xFFFFFFFF,  0,  signed=False)

    class _RESPONSE_0(Register):

        class _RESPONSE_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RESPONSE_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RESPONSE_0", parent, access, address, signed)
            self.RESPONSE_0  =  self._RESPONSE_0(self,  Access.RW,  0xFFFFFFFF,  0,  signed=False)

    class _RESPONSE_1(Register):

        class _RESPONSE_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RESPONSE_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RESPONSE_1", parent, access, address, signed)
            self.RESPONSE_1  =  self._RESPONSE_1(self,  Access.RW,  0xFFFFFFFF,  0,  signed=False)

    class _RESPONSE_2(Register):

        class _RESPONSE_2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RESPONSE_2", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RESPONSE_2", parent, access, address, signed)
            self.RESPONSE_2  =  self._RESPONSE_2(self,  Access.RW,  0xFFFFFFFF,  0,  signed=False)

    class _RESPONSE_3(Register):

        class _RESPONSE_3(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("RESPONSE_3", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("RESPONSE_3", parent, access, address, signed)
            self.RESPONSE_3  =  self._RESPONSE_3(self,  Access.RW,  0xFFFFFFFF,  0,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("IO_CONTROLLER", channel, block, width)
        self.CONTROL     =  self._CONTROL(   self,  Access.RW,  0x0380,  False)
        self.COMMAND     =  self._COMMAND(   self,  Access.RW,  0x0381,  False)
        self.RESPONSE_0  =  self._RESPONSE_0(self,  Access.RW,  0x0382,  False)
        self.RESPONSE_1  =  self._RESPONSE_1(self,  Access.RW,  0x0383,  False)
        self.RESPONSE_2  =  self._RESPONSE_2(self,  Access.RW,  0x0384,  False)
        self.RESPONSE_3  =  self._RESPONSE_3(self,  Access.RW,  0x0385,  False)

class _TM_OTP(RegisterGroup):

    class _TM_ANA0(Register):

        class _TM_ALVP_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ALVP_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ALVN_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ALVN_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OSFT_TBUF(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OSFT_TBUF", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PMOS_TBUF(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PMOS_TBUF", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_BUF_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_BUF_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_ANAHV(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_ANAHV", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_VDD_SNS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_VDD_SNS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TMLDO_OPEN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TMLDO_OPEN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_REF(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.HIZ0  =  Option(0,  parent,  "HIZ0")
                    self.HIZ1  =  Option(1,  parent,  "HIZ1")
                    self.HIZ2  =  Option(2,  parent,  "HIZ2")
                    self.V0P9  =  Option(3,  parent,  "V0P9")
                    self.DVBE  =  Option(4,  parent,  "DVBE")
                    self.VBE   =  Option(5,  parent,  "VBE")
                    self.VBG   =  Option(6,  parent,  "VBG")
                    self.VREF  =  Option(7,  parent,  "VREF")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_REF", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _TM_GTEST(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_GTEST", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TLIM_DSBL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TLIM_DSBL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_SHUT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_SHUT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _IREF_MIR_TM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("IREF_MIR_TM", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_IBIAS(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.OFF               =  Option(0,  parent,  "OFF")
                    self.IREF_TEST_LV      =  Option(1,  parent,  "IREF_TEST_LV")
                    self.IPU_ZTAT_TST      =  Option(3,  parent,  "IPU_ZTAT_TST")
                    self.I_PU_BGR_TST      =  Option(4,  parent,  "I_PU_BGR_TST")
                    self.VREF_BUF_MIN_VSS  =  Option(5,  parent,  "VREF_BUF_MIN_VSS")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_IBIAS", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _TM_PMP_ANA(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NORMAL   =  Option(0,  parent,  "NORMAL")
                    self.VM       =  Option(1,  parent,  "VM")
                    self.VMM18    =  Option(2,  parent,  "VMM18")
                    self.VMP18    =  Option(3,  parent,  "VMP18")
                    self.VPMPM18  =  Option(4,  parent,  "VPMPM18")
                    self.VBE      =  Option(5,  parent,  "VBE")
                    self.VBG      =  Option(6,  parent,  "VBG")
                    self.VREF     =  Option(7,  parent,  "VREF")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_PMP_ANA", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _TM_PMP_DIG(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NORMAL               =  Option(0,  parent,  "NORMAL")
                    self.CP_OK                =  Option(1,  parent,  "CP_OK")
                    self.CLK_TMDIG_PMP        =  Option(2,  parent,  "CLK_TMDIG_PMP")
                    self.CP_OK_NHH_TMDIG_PMP  =  Option(3,  parent,  "CP_OK_NHH_TMDIG_PMP")
                    self.NORMAL1              =  Option(4,  parent,  "NORMAL1")
                    self.CHARGING             =  Option(5,  parent,  "CHARGING")
                    self.PUMPING              =  Option(6,  parent,  "PUMPING")
                    self.HIZ                  =  Option(7,  parent,  "HIZ")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_PMP_DIG", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _REFBUF_CSA_TM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REFBUF_CSA_TM", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _REFBUF_ENC_TM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REFBUF_ENC_TM", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_CSA_SEL_TM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CSA_SEL_TM", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_ENC_SEL_TM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_ENC_SEL_TM", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_ANA0", parent, access, address, signed)
            self.TM_ALVP_EN      =  self._TM_ALVP_EN(    self,  Access.RW,  0x00000001,  0,   signed=False)
            self.TM_ALVN_EN      =  self._TM_ALVN_EN(    self,  Access.RW,  0x00000002,  1,   signed=False)
            self.OSFT_TBUF       =  self._OSFT_TBUF(     self,  Access.RW,  0x00000004,  2,   signed=False)
            self.PMOS_TBUF       =  self._PMOS_TBUF(     self,  Access.RW,  0x00000008,  3,   signed=False)
            self.TM_BUF_EN       =  self._TM_BUF_EN(     self,  Access.RW,  0x00000010,  4,   signed=False)
            self.EN_ANAHV        =  self._EN_ANAHV(      self,  Access.RW,  0x00000020,  5,   signed=False)
            self.TM_VDD_SNS      =  self._TM_VDD_SNS(    self,  Access.RW,  0x00000040,  6,   signed=False)
            self.TMLDO_OPEN      =  self._TMLDO_OPEN(    self,  Access.RW,  0x00000080,  7,   signed=False)
            self.TM_REF          =  self._TM_REF(        self,  Access.RW,  0x00000700,  8,   signed=False)
            self.TM_GTEST        =  self._TM_GTEST(      self,  Access.RW,  0x00000800,  11,  signed=False)
            self.TLIM_DSBL       =  self._TLIM_DSBL(     self,  Access.RW,  0x00001000,  12,  signed=False)
            self.TM_SHUT         =  self._TM_SHUT(       self,  Access.RW,  0x00002000,  13,  signed=False)
            self.IREF_MIR_TM     =  self._IREF_MIR_TM(   self,  Access.RW,  0x00004000,  14,  signed=False)
            self.TM_IBIAS        =  self._TM_IBIAS(      self,  Access.RW,  0x00078000,  15,  signed=False)
            self.TM_PMP_ANA      =  self._TM_PMP_ANA(    self,  Access.RW,  0x00380000,  19,  signed=False)
            self.TM_PMP_DIG      =  self._TM_PMP_DIG(    self,  Access.RW,  0x01C00000,  22,  signed=False)
            self.REFBUF_CSA_TM   =  self._REFBUF_CSA_TM( self,  Access.RW,  0x06000000,  25,  signed=False)
            self.REFBUF_ENC_TM   =  self._REFBUF_ENC_TM( self,  Access.RW,  0x18000000,  27,  signed=False)
            self.ADC_CSA_SEL_TM  =  self._ADC_CSA_SEL_TM(self,  Access.RW,  0x20000000,  29,  signed=False)
            self.ADC_ENC_SEL_TM  =  self._ADC_ENC_SEL_TM(self,  Access.RW,  0x40000000,  30,  signed=False)

    class _TM_ANA1(Register):

        class _TM_CH1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_CH1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_CH2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_CH2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_CH3(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_CH3", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ANABUS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ANABUS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_DIGBUS1(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.LOW            =  Option(0,   parent,  "LOW")
                    self.F_HSONFB       =  Option(1,   parent,  "F_HSONFB")
                    self.F_OUTH         =  Option(2,   parent,  "F_OUTH")
                    self.F_HSON         =  Option(3,   parent,  "F_HSON")
                    self.F_LSDIODE_ON   =  Option(4,   parent,  "F_LSDIODE_ON")
                    self.F_DL1          =  Option(5,   parent,  "F_DL1")
                    self.F_DH1          =  Option(6,   parent,  "F_DH1")
                    self.F_OCPH_CMPOUT  =  Option(7,   parent,  "F_OCPH_CMPOUT")
                    self.F_OCPL_CMPOUT  =  Option(8,   parent,  "F_OCPL_CMPOUT")
                    self.F_LOW          =  Option(9,   parent,  "F_LOW")
                    self.F_ISEN_OSCTM   =  Option(10,  parent,  "F_ISEN_OSCTM")
                    self.S_TH_OUT       =  Option(11,  parent,  "S_TH_OUT")
                    self.F_OUTLOW       =  Option(12,  parent,  "F_OUTLOW")
                    self.F_LSONGB       =  Option(13,  parent,  "F_LSONGB")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_DIGBUS1", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _TM_DIGBUS2(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.LOW              =  Option(0,   parent,  "LOW")
                    self.F_DL2            =  Option(1,   parent,  "F_DL2")
                    self.F_DH2            =  Option(2,   parent,  "F_DH2")
                    self.LOW1             =  Option(3,   parent,  "LOW1")
                    self.F_SHRT2G         =  Option(4,   parent,  "F_SHRT2G")
                    self.F_SHRT2V         =  Option(5,   parent,  "F_SHRT2V")
                    self.F_OCPH_FFOUT00   =  Option(6,   parent,  "F_OCPH_FFOUT00")
                    self.F_OCPH_FFOUT01   =  Option(7,   parent,  "F_OCPH_FFOUT01")
                    self.F_LSG_HI         =  Option(8,   parent,  "F_LSG_HI")
                    self.F_OCPL_FFOUT00   =  Option(9,   parent,  "F_OCPL_FFOUT00")
                    self.F_OCPL_FFOUT01   =  Option(10,  parent,  "F_OCPL_FFOUT01")
                    self.LOW2             =  Option(11,  parent,  "LOW2")
                    self.F_AZ_REP         =  Option(12,  parent,  "F_AZ_REP")
                    self.F_ISEN_TRACKING  =  Option(13,  parent,  "F_ISEN_TRACKING")
                    self.F_ISEN_HOLD      =  Option(14,  parent,  "F_ISEN_HOLD")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_DIGBUS2", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        class _TM_HBCMD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_HBCMD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ISENCMD(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ISENCMD", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_HBIAS(Field):

            class _Choice(Choice):
                def __init__(self, parent) -> None:
                    super().__init__(parent)
                    self.NORMAL      =  Option(0,   parent,  "NORMAL")
                    self.VPMPM18     =  Option(1,   parent,  "VPMPM18")
                    self.VMM18       =  Option(4,   parent,  "VMM18")
                    self.RON_HS_CH1  =  Option(5,   parent,  "RON_HS_CH1")
                    self.RON_HS_CH2  =  Option(6,   parent,  "RON_HS_CH2")
                    self.RON_HS_CH3  =  Option(7,   parent,  "RON_HS_CH3")
                    self.OVST        =  Option(9,   parent,  "OVST")
                    self.TM_CLIM     =  Option(10,  parent,  "TM_CLIM")

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_HBIAS", parent, access, mask, shift, signed=signed)

                self.choice = self._Choice(self)

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_ANA1", parent, access, address, signed)
            self.TM_CH1      =  self._TM_CH1(    self,  Access.RW,  0x00000001,  0,   signed=False)
            self.TM_CH2      =  self._TM_CH2(    self,  Access.RW,  0x00000002,  1,   signed=False)
            self.TM_CH3      =  self._TM_CH3(    self,  Access.RW,  0x00000004,  2,   signed=False)
            self.TM_ANABUS   =  self._TM_ANABUS( self,  Access.RW,  0x00000038,  3,   signed=False)
            self.TM_DIGBUS1  =  self._TM_DIGBUS1(self,  Access.RW,  0x000003C0,  6,   signed=False)
            self.TM_DIGBUS2  =  self._TM_DIGBUS2(self,  Access.RW,  0x00003C00,  10,  signed=False)
            self.TM_HBCMD    =  self._TM_HBCMD(  self,  Access.RW,  0x0003C000,  14,  signed=False)
            self.TM_ISENCMD  =  self._TM_ISENCMD(self,  Access.RW,  0x003C0000,  18,  signed=False)
            self.TM_HBIAS    =  self._TM_HBIAS(  self,  Access.RW,  0x03C00000,  22,  signed=False)

    class _TM_ANA2(Register):

        class _TMD_PLL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TMD_PLL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TMA_PLL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TMA_PLL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _FILTR_DIS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FILTR_DIS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PD_ENB(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PD_ENB", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_ANA2", parent, access, address, signed)
            self.TMD_PLL    =  self._TMD_PLL(  self,  Access.RW,  0x0000000F,  0,  signed=False)
            self.TMA_PLL    =  self._TMA_PLL(  self,  Access.RW,  0x00000030,  4,  signed=False)
            self.FILTR_DIS  =  self._FILTR_DIS(self,  Access.RW,  0x00000040,  6,  signed=False)
            self.PD_ENB     =  self._PD_ENB(   self,  Access.RW,  0x00000080,  7,  signed=False)

    class _TM_POWER0(Register):

        class _VDD_UVL_DFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VDD_UVL_DFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _THM_DIE_DFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("THM_DIE_DFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VS_UVLO_DFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VS_UVLO_DFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VCCIO_OK_DFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VCCIO_OK_DFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VCCIOF_OK_DFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VCCIOF_OK_DFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POK_INP_DFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POK_INP_DFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SLEEPN_DFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SLEEPN_DFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _REXT_OK_DFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REXT_OK_DFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VDD_UVL_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VDD_UVL_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _THM_DIE_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("THM_DIE_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VS_UVLO_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VS_UVLO_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VCCIO_OK_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VCCIO_OK_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VCCIOF_OK_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VCCIOF_OK_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POK_INP_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POK_INP_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SLEEPN_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SLEEPN_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _REXT_OK_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REXT_OK_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VDD_UVL_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VDD_UVL_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _THM_DIE_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("THM_DIE_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VS_UVLO_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VS_UVLO_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VCCIO_OK_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VCCIO_OK_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VCCIOF_OK_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VCCIOF_OK_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _POK_INP_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("POK_INP_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SLEEPN_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SLEEPN_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _REXT_OK_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REXT_OK_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWR_FSM_STS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWR_FSM_STS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CTR_FSM_PWR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CTR_FSM_PWR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PLS_ENA_PWR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PLS_ENA_PWR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OTP_OK_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OTP_OK_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_POWER0", parent, access, address, signed)
            self.VDD_UVL_DFT    =  self._VDD_UVL_DFT(  self,  Access.R,   0x00000001,  0,   signed=False)
            self.THM_DIE_DFT    =  self._THM_DIE_DFT(  self,  Access.R,   0x00000002,  1,   signed=False)
            self.VS_UVLO_DFT    =  self._VS_UVLO_DFT(  self,  Access.R,   0x00000004,  2,   signed=False)
            self.VCCIO_OK_DFT   =  self._VCCIO_OK_DFT( self,  Access.R,   0x00000008,  3,   signed=False)
            self.VCCIOF_OK_DFT  =  self._VCCIOF_OK_DFT(self,  Access.R,   0x00000010,  4,   signed=False)
            self.POK_INP_DFT    =  self._POK_INP_DFT(  self,  Access.R,   0x00000020,  5,   signed=False)
            self.SLEEPN_DFT     =  self._SLEEPN_DFT(   self,  Access.R,   0x00000040,  6,   signed=False)
            self.REXT_OK_DFT    =  self._REXT_OK_DFT(  self,  Access.R,   0x00000080,  7,   signed=False)
            self.VDD_UVL_FRC    =  self._VDD_UVL_FRC(  self,  Access.RW,  0x00000100,  8,   signed=False)
            self.THM_DIE_FRC    =  self._THM_DIE_FRC(  self,  Access.RW,  0x00000200,  9,   signed=False)
            self.VS_UVLO_FRC    =  self._VS_UVLO_FRC(  self,  Access.RW,  0x00000400,  10,  signed=False)
            self.VCCIO_OK_FRC   =  self._VCCIO_OK_FRC( self,  Access.RW,  0x00000800,  11,  signed=False)
            self.VCCIOF_OK_FRC  =  self._VCCIOF_OK_FRC(self,  Access.RW,  0x00001000,  12,  signed=False)
            self.POK_INP_FRC    =  self._POK_INP_FRC(  self,  Access.RW,  0x00002000,  13,  signed=False)
            self.SLEEPN_FRC     =  self._SLEEPN_FRC(   self,  Access.RW,  0x00004000,  14,  signed=False)
            self.REXT_OK_FRC    =  self._REXT_OK_FRC(  self,  Access.RW,  0x00008000,  15,  signed=False)
            self.VDD_UVL_VAL    =  self._VDD_UVL_VAL(  self,  Access.RW,  0x00010000,  16,  signed=False)
            self.THM_DIE_VAL    =  self._THM_DIE_VAL(  self,  Access.RW,  0x00020000,  17,  signed=False)
            self.VS_UVLO_VAL    =  self._VS_UVLO_VAL(  self,  Access.RW,  0x00040000,  18,  signed=False)
            self.VCCIO_OK_VAL   =  self._VCCIO_OK_VAL( self,  Access.RW,  0x00080000,  19,  signed=False)
            self.VCCIOF_OK_VAL  =  self._VCCIOF_OK_VAL(self,  Access.RW,  0x00100000,  20,  signed=False)
            self.POK_INP_VAL    =  self._POK_INP_VAL(  self,  Access.RW,  0x00200000,  21,  signed=False)
            self.SLEEPN_VAL     =  self._SLEEPN_VAL(   self,  Access.RW,  0x00400000,  22,  signed=False)
            self.REXT_OK_VAL    =  self._REXT_OK_VAL(  self,  Access.RW,  0x00800000,  23,  signed=False)
            self.PWR_FSM_STS    =  self._PWR_FSM_STS(  self,  Access.RW,  0x1F000000,  24,  signed=False)
            self.CTR_FSM_PWR    =  self._CTR_FSM_PWR(  self,  Access.RW,  0x20000000,  29,  signed=False)
            self.PLS_ENA_PWR    =  self._PLS_ENA_PWR(  self,  Access.RW,  0x40000000,  30,  signed=False)
            self.OTP_OK_BYP     =  self._OTP_OK_BYP(   self,  Access.RW,  0x80000000,  31,  signed=False)

    class _TM_POWER1(Register):

        class _CHG_PMP_DFT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CHG_PMP_DFT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CHG_PMP_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CHG_PMP_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CHG_PMP_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CHG_PMP_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_PMP_PHG_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_PMP_PHG_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_PMP_PHG_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_PMP_PHG_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_FORCE_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_FORCE_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_FORCE_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_FORCE_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PWR_FSM_RDB(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PWR_FSM_RDB", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_BIAS_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_BIAS_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_BIAS_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_BIAS_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_IREF_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_IREF_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_IREF_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_IREF_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_PMP_BIAS_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_PMP_BIAS_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_PMP_BIAS_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_PMP_BIAS_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_UVLOVM_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_UVLOVM_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_UVLOVM_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_UVLOVM_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_VMBIAS_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_VMBIAS_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_VMBIAS_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_VMBIAS_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_PLL_BIAS_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_PLL_BIAS_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_PLL_BIAS_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_PLL_BIAS_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_PLL_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_PLL_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_PLL_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_PLL_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_FORCE_VCCIOF_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_FORCE_VCCIOF_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_FORCE_VCCIOF_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_FORCE_VCCIOF_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_POWER1", parent, access, address, signed)
            self.CHG_PMP_DFT          =  self._CHG_PMP_DFT(        self,  Access.R,   0x00000001,  0,   signed=False)
            self.CHG_PMP_FRC          =  self._CHG_PMP_FRC(        self,  Access.RW,  0x00000002,  1,   signed=False)
            self.CHG_PMP_VAL          =  self._CHG_PMP_VAL(        self,  Access.RW,  0x00000004,  2,   signed=False)
            self.EN_PMP_PHG_BYP       =  self._EN_PMP_PHG_BYP(     self,  Access.RW,  0x00000008,  3,   signed=False)
            self.EN_PMP_PHG_VAL       =  self._EN_PMP_PHG_VAL(     self,  Access.RW,  0x00000010,  4,   signed=False)
            self.EN_FORCE_BYP         =  self._EN_FORCE_BYP(       self,  Access.RW,  0x00000020,  5,   signed=False)
            self.EN_FORCE_VAL         =  self._EN_FORCE_VAL(       self,  Access.RW,  0x00000040,  6,   signed=False)
            self.PWR_FSM_RDB          =  self._PWR_FSM_RDB(        self,  Access.R,   0x00000F80,  7,   signed=False)
            self.EN_BIAS_BYP          =  self._EN_BIAS_BYP(        self,  Access.RW,  0x00001000,  12,  signed=False)
            self.EN_BIAS_VAL          =  self._EN_BIAS_VAL(        self,  Access.RW,  0x00002000,  13,  signed=False)
            self.EN_IREF_BYP          =  self._EN_IREF_BYP(        self,  Access.RW,  0x00004000,  14,  signed=False)
            self.EN_IREF_VAL          =  self._EN_IREF_VAL(        self,  Access.RW,  0x00008000,  15,  signed=False)
            self.EN_PMP_BIAS_BYP      =  self._EN_PMP_BIAS_BYP(    self,  Access.RW,  0x00010000,  16,  signed=False)
            self.EN_PMP_BIAS_VAL      =  self._EN_PMP_BIAS_VAL(    self,  Access.RW,  0x00020000,  17,  signed=False)
            self.EN_UVLOVM_BYP        =  self._EN_UVLOVM_BYP(      self,  Access.RW,  0x00040000,  18,  signed=False)
            self.EN_UVLOVM_VAL        =  self._EN_UVLOVM_VAL(      self,  Access.RW,  0x00080000,  19,  signed=False)
            self.EN_VMBIAS_BYP        =  self._EN_VMBIAS_BYP(      self,  Access.RW,  0x00100000,  20,  signed=False)
            self.EN_VMBIAS_VAL        =  self._EN_VMBIAS_VAL(      self,  Access.RW,  0x00200000,  21,  signed=False)
            self.EN_PLL_BIAS_BYP      =  self._EN_PLL_BIAS_BYP(    self,  Access.RW,  0x00400000,  22,  signed=False)
            self.EN_PLL_BIAS_VAL      =  self._EN_PLL_BIAS_VAL(    self,  Access.RW,  0x00800000,  23,  signed=False)
            self.EN_PLL_BYP           =  self._EN_PLL_BYP(         self,  Access.RW,  0x01000000,  24,  signed=False)
            self.EN_PLL_VAL           =  self._EN_PLL_VAL(         self,  Access.RW,  0x02000000,  25,  signed=False)
            self.EN_FORCE_VCCIOF_BYP  =  self._EN_FORCE_VCCIOF_BYP(self,  Access.RW,  0x04000000,  26,  signed=False)
            self.EN_FORCE_VCCIOF_VAL  =  self._EN_FORCE_VCCIOF_VAL(self,  Access.RW,  0x08000000,  27,  signed=False)

    class _TM_MUX(Register):

        class _EN_DOUT0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_DOUT0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SEL_DOUT0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SEL_DOUT0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_DOUT1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_DOUT1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SEL_DOUT1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SEL_DOUT1", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_MUX", parent, access, address, signed)
            self.EN_DOUT0   =  self._EN_DOUT0( self,  Access.RW,  0x00000001,  0,  signed=False)
            self.SEL_DOUT0  =  self._SEL_DOUT0(self,  Access.RW,  0x0000007E,  1,  signed=False)
            self.EN_DOUT1   =  self._EN_DOUT1( self,  Access.RW,  0x00000080,  7,  signed=False)
            self.SEL_DOUT1  =  self._SEL_DOUT1(self,  Access.RW,  0x00003F00,  8,  signed=False)

    class _OTP_0(Register):

        class _ADD_OTP_REG(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADD_OTP_REG", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _WRT_OTP_REG(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("WRT_OTP_REG", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _MSK_OTP_REG(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("MSK_OTP_REG", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _MRO_OTP_REG(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("MRO_OTP_REG", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VDD_ON(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VDD_ON", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _VPP_ON(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("VPP_ON", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("OTP_0", parent, access, address, signed)
            self.ADD_OTP_REG  =  self._ADD_OTP_REG(self,  Access.RW,  0x0000000F,  0,   signed=False)
            self.WRT_OTP_REG  =  self._WRT_OTP_REG(self,  Access.RW,  0x0000FF00,  8,   signed=False)
            self.MSK_OTP_REG  =  self._MSK_OTP_REG(self,  Access.RW,  0x00FF0000,  16,  signed=False)
            self.MRO_OTP_REG  =  self._MRO_OTP_REG(self,  Access.RW,  0x3F000000,  24,  signed=False)
            self.VDD_ON       =  self._VDD_ON(     self,  Access.RW,  0x40000000,  30,  signed=False)
            self.VPP_ON       =  self._VPP_ON(     self,  Access.RW,  0x80000000,  31,  signed=False)

    class _OTP_1(Register):

        class _PROG_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PROG_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LOAD_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LOAD_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PPM_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PPM_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLK_PLS_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_PLS_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _QPM_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("QPM_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PROG_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PROG_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LOAD_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LOAD_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PPM_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PPM_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLK_PLS_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_PLS_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _QPM_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("QPM_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PROG_2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PROG_2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _LOAD_2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("LOAD_2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PPM_2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PPM_2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CLK_PLS_2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CLK_PLS_2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _QPM_2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("QPM_2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _PROTO(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PROTO", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ECC_ENA_REG(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ECC_ENA_REG", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("OTP_1", parent, access, address, signed)
            self.PROG_0       =  self._PROG_0(     self,  Access.RW,  0x00000001,  0,   signed=False)
            self.LOAD_0       =  self._LOAD_0(     self,  Access.RW,  0x00000002,  1,   signed=False)
            self.PPM_0        =  self._PPM_0(      self,  Access.RW,  0x00000004,  2,   signed=False)
            self.CLK_PLS_0    =  self._CLK_PLS_0(  self,  Access.RW,  0x00000008,  3,   signed=False)
            self.QPM_0        =  self._QPM_0(      self,  Access.R,   0x00000010,  4,   signed=False)
            self.PROG_1       =  self._PROG_1(     self,  Access.RW,  0x00000100,  8,   signed=False)
            self.LOAD_1       =  self._LOAD_1(     self,  Access.RW,  0x00000200,  9,   signed=False)
            self.PPM_1        =  self._PPM_1(      self,  Access.RW,  0x00000400,  10,  signed=False)
            self.CLK_PLS_1    =  self._CLK_PLS_1(  self,  Access.RW,  0x00000800,  11,  signed=False)
            self.QPM_1        =  self._QPM_1(      self,  Access.R,   0x00001000,  12,  signed=False)
            self.PROG_2       =  self._PROG_2(     self,  Access.RW,  0x00010000,  16,  signed=False)
            self.LOAD_2       =  self._LOAD_2(     self,  Access.RW,  0x00020000,  17,  signed=False)
            self.PPM_2        =  self._PPM_2(      self,  Access.RW,  0x00040000,  18,  signed=False)
            self.CLK_PLS_2    =  self._CLK_PLS_2(  self,  Access.RW,  0x00080000,  19,  signed=False)
            self.QPM_2        =  self._QPM_2(      self,  Access.R,   0x00100000,  20,  signed=False)
            self.PROTO        =  self._PROTO(      self,  Access.RW,  0x40000000,  30,  signed=False)
            self.ECC_ENA_REG  =  self._ECC_ENA_REG(self,  Access.RW,  0x80000000,  31,  signed=False)

    class _OTP_2(Register):

        class _READ_DATA_0(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("READ_DATA_0", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _READ_DATA_1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("READ_DATA_1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _READ_DATA_2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("READ_DATA_2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TRM_VAL_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TRM_VAL_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _STP_RED_PLS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STP_RED_PLS", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("OTP_2", parent, access, address, signed)
            self.READ_DATA_0  =  self._READ_DATA_0(self,  Access.R,   0x000000FF,  0,   signed=False)
            self.READ_DATA_1  =  self._READ_DATA_1(self,  Access.R,   0x0000FF00,  8,   signed=False)
            self.READ_DATA_2  =  self._READ_DATA_2(self,  Access.R,   0x00FF0000,  16,  signed=False)
            self.TRM_VAL_FRC  =  self._TRM_VAL_FRC(self,  Access.RW,  0x40000000,  30,  signed=False)
            self.STP_RED_PLS  =  self._STP_RED_PLS(self,  Access.RW,  0x80000000,  31,  signed=False)

    class _OTP_RD_VAL(Register):

        class _OTP_VAL_SLCT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OTP_VAL_SLCT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OTP_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OTP_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("OTP_RD_VAL", parent, access, address, signed)
            self.OTP_VAL_SLCT  =  self._OTP_VAL_SLCT(self,  Access.RW,  0x0000000F,  0,  signed=False)
            self.OTP_VAL       =  self._OTP_VAL(     self,  Access.R,   0xFFFFFF00,  8,  signed=False)

    class _PELICAN_CTRL(Register):

        class _STANDALONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("STANDALONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TEST_MODE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TEST_MODE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _OTP_SCL_OD_ACTIVE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("OTP_SCL_OD_ACTIVE", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PELICAN_CTRL", parent, access, address, signed)
            self.STANDALONE         =  self._STANDALONE(       self,  Access.R,  0x00000001,  0,  signed=False)
            self.TEST_MODE          =  self._TEST_MODE(        self,  Access.R,  0x00000002,  1,  signed=False)
            self.OTP_SCL_OD_ACTIVE  =  self._OTP_SCL_OD_ACTIVE(self,  Access.R,  0x00000004,  2,  signed=False)

    class _PELICAN_TM_CTRL(Register):

        class _PELICAN_PERM_RESET(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("PELICAN_PERM_RESET", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _BIST_START(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("BIST_START", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _FINISH_ROM_TM(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FINISH_ROM_TM", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ADC_INIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ADC_INIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_LUT_RAM_BIST_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_LUT_RAM_BIST_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_LUT_RAM_BIST_START(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_LUT_RAM_BIST_START", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ISEN_TRIM_WAIT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ISEN_TRIM_WAIT", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("PELICAN_TM_CTRL", parent, access, address, signed)
            self.PELICAN_PERM_RESET     =  self._PELICAN_PERM_RESET(   self,  Access.RW,  0x00000001,  0,  signed=False)
            self.BIST_START             =  self._BIST_START(           self,  Access.RW,  0x00000002,  1,  signed=False)
            self.FINISH_ROM_TM          =  self._FINISH_ROM_TM(        self,  Access.RW,  0x00000004,  2,  signed=False)
            self.TM_ADC_INIT            =  self._TM_ADC_INIT(          self,  Access.RW,  0x00000008,  3,  signed=False)
            self.TM_LUT_RAM_BIST_EN     =  self._TM_LUT_RAM_BIST_EN(   self,  Access.RW,  0x00000010,  4,  signed=False)
            self.TM_LUT_RAM_BIST_START  =  self._TM_LUT_RAM_BIST_START(self,  Access.RW,  0x00000020,  5,  signed=False)
            self.TM_ISEN_TRIM_WAIT      =  self._TM_ISEN_TRIM_WAIT(    self,  Access.RW,  0x0000FF00,  8,  signed=False)

    class _TM_ROM_CTRL(Register):

        class _TM_ROM_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ROM_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ROM_ADDR(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ROM_ADDR", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ROM_DATA(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ROM_DATA", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_ROM_CTRL", parent, access, address, signed)
            self.TM_ROM_EN    =  self._TM_ROM_EN(  self,  Access.RW,  0x00000001,  0,   signed=False)
            self.TM_ROM_ADDR  =  self._TM_ROM_ADDR(self,  Access.RW,  0x00007FF0,  4,   signed=False)
            self.TM_ROM_DATA  =  self._TM_ROM_DATA(self,  Access.R,   0xFFFF0000,  16,  signed=False)

    class _ADC_TM_CTRL(Register):

        class _TM_ADC_SLCT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ADC_SLCT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ADC_ONE_SAMPLE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ADC_ONE_SAMPLE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_EN_ADC_FORCE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_EN_ADC_FORCE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_EN_ADC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_EN_ADC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_EN_ADC_BIAS_FORCE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_EN_ADC_BIAS_FORCE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_EN_ADC_BIAS(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_EN_ADC_BIAS", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_RESETN_FORCE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_RESETN_FORCE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_RESETN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_RESETN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_CONF_DONE_FORCE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_CONF_DONE_FORCE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_CONF_DONE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_CONF_DONE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ADC_READY(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ADC_READY", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ADC_DEC_OUT(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ADC_DEC_OUT", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_ADC_SCAN_EN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ADC_SCAN_EN", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("ADC_TM_CTRL", parent, access, address, signed)
            self.TM_ADC_SLCT           =  self._TM_ADC_SLCT(         self,  Access.RW,  0x00000003,  0,   signed=False)
            self.TM_ADC_ONE_SAMPLE     =  self._TM_ADC_ONE_SAMPLE(   self,  Access.RW,  0x00000004,  2,   signed=False)
            self.TM_EN_ADC_FORCE       =  self._TM_EN_ADC_FORCE(     self,  Access.RW,  0x00000008,  3,   signed=False)
            self.TM_EN_ADC             =  self._TM_EN_ADC(           self,  Access.RW,  0x00000010,  4,   signed=False)
            self.TM_EN_ADC_BIAS_FORCE  =  self._TM_EN_ADC_BIAS_FORCE(self,  Access.RW,  0x00000020,  5,   signed=False)
            self.TM_EN_ADC_BIAS        =  self._TM_EN_ADC_BIAS(      self,  Access.RW,  0x00000040,  6,   signed=False)
            self.TM_RESETN_FORCE       =  self._TM_RESETN_FORCE(     self,  Access.RW,  0x00000080,  7,   signed=False)
            self.TM_RESETN             =  self._TM_RESETN(           self,  Access.RW,  0x00000100,  8,   signed=False)
            self.TM_CONF_DONE_FORCE    =  self._TM_CONF_DONE_FORCE(  self,  Access.RW,  0x00000200,  9,   signed=False)
            self.TM_CONF_DONE          =  self._TM_CONF_DONE(        self,  Access.RW,  0x00000400,  10,  signed=False)
            self.TM_ADC_READY          =  self._TM_ADC_READY(        self,  Access.R,   0x00001800,  11,  signed=False)
            self.TM_ADC_DEC_OUT        =  self._TM_ADC_DEC_OUT(      self,  Access.R,   0x7FFFE000,  13,  signed=False)
            self.TM_ADC_SCAN_EN        =  self._TM_ADC_SCAN_EN(      self,  Access.RW,  0x80000000,  31,  signed=False)

    class _TM_ORDER(Register):

        class _TM_ORDER(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_ORDER", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_ORDER", parent, access, address, signed)
            self.TM_ORDER  =  self._TM_ORDER(self,  Access.RW,  0xFFFFFFFF,  0,  signed=False)

    class _TM_CORE0(Register):

        class _CH1_H_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CH1_H_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CH2_H_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CH2_H_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CH3_H_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CH3_H_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CH1_L_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CH1_L_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CH2_L_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CH2_L_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CH3_L_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CH3_L_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CH1_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CH1_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CH2_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CH2_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _CH3_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("CH3_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_CH_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_CH_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _EN_CH_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("EN_CH_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_UV_CP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_UV_CP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_S2G_CH1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_S2G_CH1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_S2G_CH2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_S2G_CH2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_S2G_CH3(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_S2G_CH3", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_S2V_CH1(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_S2V_CH1", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_S2V_CH2(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_S2V_CH2", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TM_S2V_CH3(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TM_S2V_CH3", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_CORE0", parent, access, address, signed)
            self.CH1_H_VAL   =  self._CH1_H_VAL( self,  Access.RW,  0x00000001,  0,   signed=False)
            self.CH2_H_VAL   =  self._CH2_H_VAL( self,  Access.RW,  0x00000002,  1,   signed=False)
            self.CH3_H_VAL   =  self._CH3_H_VAL( self,  Access.RW,  0x00000004,  2,   signed=False)
            self.CH1_L_VAL   =  self._CH1_L_VAL( self,  Access.RW,  0x00000008,  3,   signed=False)
            self.CH2_L_VAL   =  self._CH2_L_VAL( self,  Access.RW,  0x00000010,  4,   signed=False)
            self.CH3_L_VAL   =  self._CH3_L_VAL( self,  Access.RW,  0x00000020,  5,   signed=False)
            self.CH1_BYP     =  self._CH1_BYP(   self,  Access.RW,  0x00000040,  6,   signed=False)
            self.CH2_BYP     =  self._CH2_BYP(   self,  Access.RW,  0x00000080,  7,   signed=False)
            self.CH3_BYP     =  self._CH3_BYP(   self,  Access.RW,  0x00000100,  8,   signed=False)
            self.EN_CH_VAL   =  self._EN_CH_VAL( self,  Access.RW,  0x00000200,  9,   signed=False)
            self.EN_CH_BYP   =  self._EN_CH_BYP( self,  Access.RW,  0x00000400,  10,  signed=False)
            self.TM_UV_CP    =  self._TM_UV_CP(  self,  Access.R,   0x00000800,  11,  signed=False)
            self.TM_S2G_CH1  =  self._TM_S2G_CH1(self,  Access.R,   0x00001000,  12,  signed=False)
            self.TM_S2G_CH2  =  self._TM_S2G_CH2(self,  Access.R,   0x00002000,  13,  signed=False)
            self.TM_S2G_CH3  =  self._TM_S2G_CH3(self,  Access.R,   0x00004000,  14,  signed=False)
            self.TM_S2V_CH1  =  self._TM_S2V_CH1(self,  Access.R,   0x00008000,  15,  signed=False)
            self.TM_S2V_CH2  =  self._TM_S2V_CH2(self,  Access.R,   0x00010000,  16,  signed=False)
            self.TM_S2V_CH3  =  self._TM_S2V_CH3(self,  Access.R,   0x00020000,  17,  signed=False)

    class _TM_CORE1(Register):

        class _FAULTN_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FAULTN_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SDO_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SDO_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TXD_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TXD_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _REFR_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REFR_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENCA_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENCA_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENCN_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENCN_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_U_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_U_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_V_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_V_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_W_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_W_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _FAULTN_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("FAULTN_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _SDO_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("SDO_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _TXD_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("TXD_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _REFR_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("REFR_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENCA_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENCA_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ENCN_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ENCN_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_U_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_U_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_V_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_V_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _HALL_W_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("HALL_W_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _UART_RXD2TXD_DELAY(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("UART_RXD2TXD_DELAY", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _I2C_SCL2SDA_DELAY(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("I2C_SCL2SDA_DELAY", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_CORE1", parent, access, address, signed)
            self.FAULTN_BYP          =  self._FAULTN_BYP(        self,  Access.RW,  0x00000001,  0,   signed=False)
            self.SDO_BYP             =  self._SDO_BYP(           self,  Access.RW,  0x00000002,  1,   signed=False)
            self.TXD_BYP             =  self._TXD_BYP(           self,  Access.RW,  0x00000004,  2,   signed=False)
            self.REFR_BYP            =  self._REFR_BYP(          self,  Access.RW,  0x00000008,  3,   signed=False)
            self.ENCA_BYP            =  self._ENCA_BYP(          self,  Access.RW,  0x00000010,  4,   signed=False)
            self.ENCN_BYP            =  self._ENCN_BYP(          self,  Access.RW,  0x00000020,  5,   signed=False)
            self.HALL_U_BYP          =  self._HALL_U_BYP(        self,  Access.RW,  0x00000040,  6,   signed=False)
            self.HALL_V_BYP          =  self._HALL_V_BYP(        self,  Access.RW,  0x00000080,  7,   signed=False)
            self.HALL_W_BYP          =  self._HALL_W_BYP(        self,  Access.RW,  0x00000100,  8,   signed=False)
            self.FAULTN_VAL          =  self._FAULTN_VAL(        self,  Access.RW,  0x00000200,  9,   signed=False)
            self.SDO_VAL             =  self._SDO_VAL(           self,  Access.RW,  0x00000400,  10,  signed=False)
            self.TXD_VAL             =  self._TXD_VAL(           self,  Access.RW,  0x00000800,  11,  signed=False)
            self.REFR_VAL            =  self._REFR_VAL(          self,  Access.RW,  0x00001000,  12,  signed=False)
            self.ENCA_VAL            =  self._ENCA_VAL(          self,  Access.RW,  0x00002000,  13,  signed=False)
            self.ENCN_VAL            =  self._ENCN_VAL(          self,  Access.RW,  0x00004000,  14,  signed=False)
            self.HALL_U_VAL          =  self._HALL_U_VAL(        self,  Access.RW,  0x00008000,  15,  signed=False)
            self.HALL_V_VAL          =  self._HALL_V_VAL(        self,  Access.RW,  0x00010000,  16,  signed=False)
            self.HALL_W_VAL          =  self._HALL_W_VAL(        self,  Access.RW,  0x00020000,  17,  signed=False)
            self.UART_RXD2TXD_DELAY  =  self._UART_RXD2TXD_DELAY(self,  Access.RW,  0x00040000,  18,  signed=False)
            self.I2C_SCL2SDA_DELAY   =  self._I2C_SCL2SDA_DELAY( self,  Access.RW,  0x00080000,  19,  signed=False)

    class _TM_CORE_ADC(Register):

        class _ADC_CSA_FREERUN(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CSA_FREERUN", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_CSA_SEL_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CSA_SEL_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_CSA_SEL_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CSA_SEL_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_ENC_SEL_BYP(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_ENC_SEL_BYP", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_ENC_SEL_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_ENC_SEL_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_CSA_ENC_OFST(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CSA_ENC_OFST", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_FRC_CHOP_FORCE(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_FRC_CHOP_FORCE", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_CHOP_FORCE_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CHOP_FORCE_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_SKIP_CAL_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_SKIP_CAL_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_SKIP_CAL_FRC_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_SKIP_CAL_FRC_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_VOSCAL_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_VOSCAL_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_VOSCAL_FRC_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_VOSCAL_FRC_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_CFG_VCM_FRC(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CFG_VCM_FRC", parent, access, mask, shift, signed=signed)

                self.choice = None

        class _ADC_CFG_VCM_FRC_VAL(Field):

            def __init__(self, parent, access, mask, shift, signed):
                super().__init__("ADC_CFG_VCM_FRC_VAL", parent, access, mask, shift, signed=signed)

                self.choice = None

        def __init__(self, parent, access, address, signed):
            super().__init__("TM_CORE_ADC", parent, access, address, signed)
            self.ADC_CSA_FREERUN       =  self._ADC_CSA_FREERUN(     self,  Access.RW,  0x00000001,  0,   signed=False)
            self.ADC_CSA_SEL_BYP       =  self._ADC_CSA_SEL_BYP(     self,  Access.RW,  0x00000002,  1,   signed=False)
            self.ADC_CSA_SEL_FRC       =  self._ADC_CSA_SEL_FRC(     self,  Access.RW,  0x0000000C,  2,   signed=False)
            self.ADC_ENC_SEL_BYP       =  self._ADC_ENC_SEL_BYP(     self,  Access.RW,  0x00000010,  4,   signed=False)
            self.ADC_ENC_SEL_FRC       =  self._ADC_ENC_SEL_FRC(     self,  Access.RW,  0x000001E0,  5,   signed=False)
            self.ADC_CSA_ENC_OFST      =  self._ADC_CSA_ENC_OFST(    self,  Access.RW,  0x00000200,  9,   signed=False)
            self.ADC_FRC_CHOP_FORCE    =  self._ADC_FRC_CHOP_FORCE(  self,  Access.RW,  0x00003000,  12,  signed=False)
            self.ADC_CHOP_FORCE_VAL    =  self._ADC_CHOP_FORCE_VAL(  self,  Access.RW,  0x0000C000,  14,  signed=False)
            self.ADC_SKIP_CAL_FRC      =  self._ADC_SKIP_CAL_FRC(    self,  Access.RW,  0x00010000,  16,  signed=False)
            self.ADC_SKIP_CAL_FRC_VAL  =  self._ADC_SKIP_CAL_FRC_VAL(self,  Access.RW,  0x00060000,  17,  signed=False)
            self.ADC_VOSCAL_FRC        =  self._ADC_VOSCAL_FRC(      self,  Access.RW,  0x00100000,  20,  signed=False)
            self.ADC_VOSCAL_FRC_VAL    =  self._ADC_VOSCAL_FRC_VAL(  self,  Access.RW,  0x00600000,  21,  signed=False)
            self.ADC_CFG_VCM_FRC       =  self._ADC_CFG_VCM_FRC(     self,  Access.RW,  0x01000000,  24,  signed=False)
            self.ADC_CFG_VCM_FRC_VAL   =  self._ADC_CFG_VCM_FRC_VAL( self,  Access.RW,  0x02000000,  25,  signed=False)

    def __init__(self, channel, block, width):
        super().__init__("TM_OTP", channel, block, width)
        self.TM_ANA0          =  self._TM_ANA0(        self,  Access.RW,  0x03C0,  False)
        self.TM_ANA1          =  self._TM_ANA1(        self,  Access.RW,  0x03C1,  False)
        self.TM_ANA2          =  self._TM_ANA2(        self,  Access.RW,  0x03C2,  False)
        self.TM_POWER0        =  self._TM_POWER0(      self,  Access.RW,  0x03C3,  False)
        self.TM_POWER1        =  self._TM_POWER1(      self,  Access.RW,  0x03C4,  False)
        self.TM_MUX           =  self._TM_MUX(         self,  Access.RW,  0x03C5,  False)
        self.OTP_0            =  self._OTP_0(          self,  Access.RW,  0x03C6,  False)
        self.OTP_1            =  self._OTP_1(          self,  Access.RW,  0x03C7,  False)
        self.OTP_2            =  self._OTP_2(          self,  Access.RW,  0x03C8,  False)
        self.OTP_RD_VAL       =  self._OTP_RD_VAL(     self,  Access.RW,  0x03C9,  False)
        self.PELICAN_CTRL     =  self._PELICAN_CTRL(   self,  Access.R,   0x03CA,  False)
        self.PELICAN_TM_CTRL  =  self._PELICAN_TM_CTRL(self,  Access.RW,  0x03CB,  False)
        self.TM_ROM_CTRL      =  self._TM_ROM_CTRL(    self,  Access.RW,  0x03CC,  False)
        self.ADC_TM_CTRL      =  self._ADC_TM_CTRL(    self,  Access.RW,  0x03CE,  False)
        self.TM_ORDER         =  self._TM_ORDER(       self,  Access.RW,  0x03CF,  False)
        self.TM_CORE0         =  self._TM_CORE0(       self,  Access.RW,  0x03D0,  False)
        self.TM_CORE1         =  self._TM_CORE1(       self,  Access.RW,  0x03D1,  False)
        self.TM_CORE_ADC      =  self._TM_CORE_ADC(    self,  Access.RW,  0x03D2,  False)
