from typing import List, Dict
from src.psu_unifier.drivers.interface import IPowerSupply, ChannelInfo

class VirtualDriver(IPowerSupply):
    def __init__(self):
        self.connected = False
        self.output_enabled = False
        self.channels_data = {
            "1": {"set_v": 0.0, "set_i": 0.0, "meas_v": 0.0, "meas_i": 0.0},
            "2": {"set_v": 0.0, "set_i": 0.0, "meas_v": 0.0, "meas_i": 0.0}
        }

    def connect(self, resource_name: str) -> None:
        self.connected = True

    def disconnect(self) -> None:
        self.connected = False

    def get_channels(self) -> List[ChannelInfo]:
        return [
            ChannelInfo("1", "Sim Ch1", 30, 5),
            ChannelInfo("2", "Sim Ch2", 30, 5)
        ]

    def set_voltage(self, channel_id: str, voltage: float) -> None:
        if channel_id in self.channels_data:
            self.channels_data[channel_id]["set_v"] = voltage
            # Simulate instantaneous response
            self.channels_data[channel_id]["meas_v"] = voltage

    def set_current(self, channel_id: str, current: float) -> None:
        if channel_id in self.channels_data:
            self.channels_data[channel_id]["set_i"] = current
            # Simulate load drawing max current (simple sim)
            self.channels_data[channel_id]["meas_i"] = current

    def get_measurements(self) -> Dict[str, Dict[str, float]]:
        res = {}
        for cid, data in self.channels_data.items():
            res[cid] = {
                "voltage": data["meas_v"] if self.output_enabled else 0.0,
                "current": data["meas_i"] if self.output_enabled else 0.0
            }
        return res

    def set_output_enable(self, enable: bool) -> None:
        self.output_enabled = enable
