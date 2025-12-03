from typing import List, Optional
from src.psu_unifier.drivers.interface import IPowerSupply
from src.psu_unifier.models.entities import DeviceModel
import logging

class ConnectionManager:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._driver: Optional[IPowerSupply] = None

    def scan_devices(self) -> List[str]:
        """Return list of available VISA resources."""
        # Placeholder for Phase 6
        return []

    def connect(self, model: DeviceModel, resource: str) -> IPowerSupply:
        """Factory method to return the correct driver instance."""
        self.logger.info(f"Connecting to {model.value} at {resource}")
        
        if model == DeviceModel.E3642A:
            from src.psu_unifier.drivers.e3642a import E3642ADriver
            self._driver = E3642ADriver()
        elif model == DeviceModel.E3631A:
            from src.psu_unifier.drivers.e3631a import E3631ADriver
            self._driver = E3631ADriver()
        elif model == DeviceModel.E36313A:
            from src.psu_unifier.drivers.other_drivers import E36313ADriver
            self._driver = E36313ADriver()
        elif model == DeviceModel.PPT1830:
            from src.psu_unifier.drivers.other_drivers import PPT1830Driver
            self._driver = PPT1830Driver()
        elif model == DeviceModel.VIRTUAL:
            from src.psu_unifier.drivers.virtual import VirtualDriver
            self._driver = VirtualDriver()
        else:
            raise NotImplementedError(f"Driver for {model.value} not implemented yet")
            
        self._driver.connect(resource)
        return self._driver

    def disconnect(self):
        if self._driver:
            self._driver.disconnect()
            self._driver = None
