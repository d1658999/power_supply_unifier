from typing import List, Optional
from src.psu_unifier.drivers.interface import IPowerSupply
from src.psu_unifier.models.entities import DeviceModel
from src.psu_unifier.services.scanner import GPIBScanner
import logging
import pyvisa

class ConnectionManager:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._driver: Optional[IPowerSupply] = None
        self._scanner = GPIBScanner()

    def scan_devices(self) -> List[str]:
        """Return list of available VISA resources."""
        return self._scanner.scan()

    def find_and_connect(self, model: DeviceModel) -> IPowerSupply:
        """
        Automatically find and connect to the specified model.
        """
        self.logger.info(f"Attempting auto-connect for {model.value}")

        # Special handling for VirtualPS
        if model == DeviceModel.VIRTUAL:
            return self.connect(model, "VIRTUAL")

        # Scan for devices
        resources = self.scan_devices()
        self.logger.info(f"Found resources: {resources}")

        if not resources:
            raise Exception("No GPIB devices found")

        # Try to connect to each and identify
        # Note: This is a simplified identification strategy. 
        # Ideally we query *IDN? and check against model strings.
        
        for resource in resources:
            try:
                # For now, we just connect to the first one if we can't verify ID
                # or we assume the user has only one device of the type connected.
                # Real implementation would open, query *IDN?, close if mismatch.
                
                # Let's try to query IDN
                rm = pyvisa.ResourceManager()
                try:
                    inst = rm.open_resource(resource)
                    idn = inst.query("*IDN?")
                    inst.close()
                    self.logger.info(f"Resource {resource} IDN: {idn.strip()}")
                    
                    # Simple substring match
                    # Model value might correspond to IDN response substring
                    # E.g. E3642A -> "E3642A"
                    model_key = model.value.replace("PPT-1830", "PPT1830") # Handle PPT mismatch if any
                    
                    if model_key in idn:
                         self.logger.info(f"Match found: {resource}")
                         return self.connect(model, resource)
                    
                except Exception as e:
                    self.logger.warning(f"Failed to query {resource}: {e}")
                    continue

            except Exception as e:
                 self.logger.error(f"Error checking {resource}: {e}")

        # Fallback: If we found resources but couldn't match ID (maybe old device?), 
        # or if we want to be aggressive, we could try the first one?
        # For safety, we raise exception if no explicit match.
        raise Exception(f"Could not find device matching {model.value}")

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