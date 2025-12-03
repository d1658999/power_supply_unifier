from enum import Enum
from dataclasses import dataclass
from typing import Optional
from src.psu_unifier.models.entities import InstrumentConfig

class ConnectionStatus(Enum):
    DISCONNECTED = "Disconnected"
    CONNECTING = "Connecting"
    CONNECTED = "Connected"
    ERROR = "Error"

@dataclass
class AppState:
    _instance = None
    
    current_config: Optional[InstrumentConfig] = None
    connection_status: ConnectionStatus = ConnectionStatus.DISCONNECTED
    last_error: str = ""

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AppState, cls).__new__(cls)
        return cls._instance
