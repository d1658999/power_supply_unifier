from enum import Enum
from dataclasses import dataclass, field
from typing import List, Optional

class DeviceModel(Enum):
    E36313A = "E36313A"
    E3631A = "E3631A"
    E3642A = "E3642A"
    PPT1830 = "PPT-1830"
    VIRTUAL = "VirtualPS"

@dataclass
class ChannelState:
    id: str
    name: str = ""
    set_voltage: float = 0.0
    set_current: float = 0.0
    measured_voltage: float = 0.0
    measured_current: float = 0.0
    is_on: bool = False

@dataclass
class InstrumentConfig:
    model: DeviceModel
    resource_name: str
    is_connected: bool = False
    global_output: bool = False
    channels: List[ChannelState] = field(default_factory=list)
