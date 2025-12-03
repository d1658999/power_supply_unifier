from typing import List, Dict
import pyvisa
import logging
from src.psu_unifier.drivers.interface import IPowerSupply, ChannelInfo

class E3642ADriver(IPowerSupply):
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.instrument = None
        self.rm = pyvisa.ResourceManager()

    def connect(self, resource_name: str) -> None:
        self.logger.info(f"Connecting to E3642A at {resource_name}")
        try:
            self.instrument = self.rm.open_resource(resource_name)
            self.instrument.write("*CLS")
            self.instrument.write("*RST")
        except Exception as e:
            self.logger.error(f"Failed to connect: {e}")
            raise

    def disconnect(self) -> None:
        if self.instrument:
            self.instrument.close()
            self.instrument = None

    def get_channels(self) -> List[ChannelInfo]:
        return [ChannelInfo(id="1", name="Output", max_voltage=20.0, max_current=0.8)]

    def set_voltage(self, channel_id: str, voltage: float) -> None:
        if self.instrument:
            self.instrument.write(f"VOLT {voltage}")

    def set_current(self, channel_id: str, current: float) -> None:
        if self.instrument:
            self.instrument.write(f"CURR {current}")

    def get_measurements(self) -> Dict[str, Dict[str, float]]:
        if not self.instrument:
            return {}
        try:
            volt = float(self.instrument.query("MEAS:VOLT?"))
            curr = float(self.instrument.query("MEAS:CURR?"))
            return {"1": {"voltage": volt, "current": curr}}
        except Exception as e:
            self.logger.error(f"Measurement failed: {e}")
            return {}

    def set_output_enable(self, enable: bool) -> None:
        if self.instrument:
            state = "ON" if enable else "OFF"
            self.instrument.write(f"OUTP {state}")
