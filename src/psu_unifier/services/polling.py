import threading
import queue
import time
import logging
from typing import Optional, Callable

class PollingService:
    def __init__(self, driver_provider: Callable, update_callback: Callable, interval: float = 2.0):
        self.driver_provider = driver_provider
        self.update_callback = update_callback
        self.interval = interval
        self.logger = logging.getLogger(__name__)
        self._stop_event = threading.Event()
        self._thread: Optional[threading.Thread] = None

    def start(self):
        if self._thread and self._thread.is_alive():
            return
        
        self._stop_event.clear()
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()
        self.logger.info("Polling service started")

    def stop(self):
        self._stop_event.set()
        if self._thread:
            self._thread.join(timeout=1.0)
        self.logger.info("Polling service stopped")

    def _loop(self):
        while not self._stop_event.is_set():
            driver = self.driver_provider()
            if driver:
                try:
                    data = driver.get_measurements()
                    self.update_callback(data)
                except Exception as e:
                    self.logger.error(f"Polling error: {e}")
            
            time.sleep(self.interval)
