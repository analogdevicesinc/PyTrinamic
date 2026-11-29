################################################################################
# Copyright © 2019 TRINAMIC Motion Control GmbH & Co. KG
# (now owned by Analog Devices, Inc.),
#
# Copyright © 2023 Analog Devices, Inc.
################################################################################

import can

from ...connections.can_tmcl_interface import CanTmclInterface


class CansubTmclInterface(CanTmclInterface):
    """
    This class implements a TMCL connection for the CSS Electronics CANsub (USB/Ethernet).
    Requires the python-can plugin: pip install python-can-cansub
    Use "<device>@<channel>" as port (e.g. 192.168.1.10@1 or aabbccdd-usb.local@1).
    """

    def __init__(self, port, datarate=1000000, host_id=2, module_id=1, timeout_s=5):
        if not isinstance(port, str):
            raise TypeError

        CanTmclInterface.__init__(self, port, datarate, host_id, module_id, timeout_s)

        self.logger.info("Connect to bus with bit-rate %s.", self._bitrate)
        try:
            self._connection = can.Bus(
                interface="cansub",
                channel=self._channel,
                bitrate=self._bitrate,
                can_filters=[{"can_id": host_id, "can_mask": 0x7FF, "extended": False}],
            )
        except can.CanError as e:
            self._connection = None
            raise ConnectionError("Failed to connect to CANsub CAN bus") from e

    @classmethod
    def list(cls):
        """
        Return a list of available connection ports as a list of strings.

        This function is required for using this interface with the
        connection manager.
        """
        try:
            return [
                str(config["channel"])
                for config in can.detect_available_configs(interfaces=["cansub"])
            ]
        except NotImplementedError:
            # python-can-cansub is not installed
            return []
