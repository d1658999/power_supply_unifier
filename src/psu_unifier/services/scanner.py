import pyvisa
import logging
from typing import List

class GPIBScanner:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.rm = pyvisa.ResourceManager()

    def scan(self) -> List[str]:
        try:
            # List resources, filtering for GPIB
            resources = self.rm.list_resources()
            gpib_resources = [r for r in resources if "GPIB" in r]
            return gpib_resources
        except Exception as e:
            self.logger.error(f"Scan failed: {e}")
            return []
