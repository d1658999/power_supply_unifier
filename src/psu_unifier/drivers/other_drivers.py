from typing import List, Dict
import pyvisa
import logging
from src.psu_unifier.drivers.interface import IPowerSupply, ChannelInfo

class E36313ADriver(IPowerSupply):
    # Similar to E3631A but modern SCPI (likely INST:SEL CH1)
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.instrument = None
        self.rm = pyvisa.ResourceManager()

    def connect(self, resource_name: str) -> None:
        self.logger.info(f"Connecting to E36313A at {resource_name}")
        self.instrument = self.rm.open_resource(resource_name)
        self.instrument.write("*CLS;*RST")

    def disconnect(self):
        if self.instrument:
            self.instrument.close()
            self.instrument = None

    def get_channels(self) -> List[ChannelInfo]:
        return [
            ChannelInfo("1", "Channel 1", 6, 10),
            ChannelInfo("2", "Channel 2", 25, 2),
            ChannelInfo("3", "Channel 3", 25, 2)
        ]

    def set_voltage(self, channel_id, voltage):
        if self.instrument:
            self.instrument.write(f"VOLT {voltage}, (@{channel_id})")

    def set_current(self, channel_id, current):
        if self.instrument:
            self.instrument.write(f"CURR {current}, (@{channel_id})")

    def get_measurements(self):
        if not self.instrument: return {}
        res = {}
        for ch in ["1", "2", "3"]:
            v = float(self.instrument.query(f"MEAS:VOLT? (@{ch})"))
            c = float(self.instrument.query(f"MEAS:CURR? (@{ch})"))
            res[ch] = {"voltage": v, "current": c}
        return res

    def set_output_enable(self, enable):
        if self.instrument:
            self.instrument.write(f"OUTP {'ON' if enable else 'OFF'}")

class PPT1830Driver(IPowerSupply):
    # Triple output, old style
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.instrument = None
        self.rm = pyvisa.ResourceManager()

    def connect(self, resource_name: str) -> None:
        self.logger.info(f"Connecting to PPT1830 at {resource_name}")
        self.instrument = self.rm.open_resource(resource_name)
        self.instrument.write("*CLS")

    def disconnect(self):
        if self.instrument:
            self.instrument.close()
            self.instrument = None

    def get_channels(self) -> List[ChannelInfo]:
        return [
            ChannelInfo("1", "Channel 1", 18, 3),
            ChannelInfo("2", "Channel 2", 18, 3),
            ChannelInfo("3", "Channel 3", 6, 5)
        ]

    def set_voltage(self, channel_id, voltage):
        if self.instrument:
            self.instrument.write(f"INST:SEL Output{channel_id}")
            self.instrument.write(f"VOLT {voltage}")

    def set_current(self, channel_id, current):
        if self.instrument:
            self.instrument.write(f"INST:SEL Output{channel_id}")
            self.instrument.write(f"CURR {current}")

    def get_measurements(self):
        # Assuming similar INST selection needed
        if not self.instrument: return {}
        res = {}
        for ch in ["1", "2", "3"]:
            self.instrument.write(f"INST:SEL Output{ch}")
            v = float(self.instrument.query("MEAS:VOLT?"))
            c = float(self.instrument.query("MEAS:CURR?"))
            res[ch] = {"voltage": v, "current": c}
        return res

    def set_output_enable(self, enable):
        if self.instrument:
            self.instrument.write(f"OUTP {'ON' if enable else 'OFF'}")
