import pytest
from src.psu_unifier.drivers.virtual import VirtualDriver

def test_virtual_driver():
    driver = VirtualDriver()
    driver.connect("any")
    
    driver.set_voltage("1", 12.0)
    driver.set_current("1", 1.5)
    driver.set_output_enable(True)
    
    meas = driver.get_measurements()
    assert meas["1"]["voltage"] == 12.0
    assert meas["1"]["current"] == 1.5 # Ideal load
    
    driver.disconnect()
