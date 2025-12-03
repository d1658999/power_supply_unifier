from abc import ABC, abstractmethod
from typing import List, Dict
from dataclasses import dataclass

@dataclass
class ChannelInfo:
    id: str
    name: str
    max_voltage: float
    max_current: float

class IPowerSupply(ABC):
    """Interface that all drivers (Real and Virtual) must implement."""

    @abstractmethod
    def connect(self, resource_name: str) -> None:
        """Establish connection to the device."""
        pass

    @abstractmethod
    def disconnect(self) -> None:
        """Close connection."""
        pass

    @abstractmethod
    def get_channels(self) -> List[ChannelInfo]:
        """Return list of available channels."""
        pass

    @abstractmethod
    def set_voltage(self, channel_id: str, voltage: float) -> None:
        """Set voltage for a specific channel."""
        pass

    @abstractmethod
    def set_current(self, channel_id: str, current: float) -> None:
        """Set current limit for a specific channel."""
        pass

    @abstractmethod
    def get_measurements(self) -> Dict[str, Dict[str, float]]:
        """
        Return current readings.
        Format: {'channel_id': {'voltage': 5.0, 'current': 0.1}}
        """
        pass

    @abstractmethod
    def set_output_enable(self, enable: bool) -> None:
        """Enable/Disable global output."""
        pass
