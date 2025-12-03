import pytest
from unittest.mock import MagicMock, patch
from src.psu_unifier.drivers.e3642a import E3642ADriver

@pytest.fixture
def mock_visa_resource():
    with patch('pyvisa.ResourceManager') as MockRM:
        mock_resource = MagicMock()
        MockRM.return_value.open_resource.return_value = mock_resource
        yield mock_resource

def test_connect(mock_visa_resource):
    driver = E3642ADriver()
    driver.connect("GPIB0::5::INSTR")
    
    mock_visa_resource.write.assert_any_call("*CLS")
    mock_visa_resource.write.assert_any_call("*RST")

def test_set_voltage(mock_visa_resource):
    driver = E3642ADriver()
    driver.connect("GPIB0::5::INSTR")
    driver.set_voltage("1", 5.5)
    
    mock_visa_resource.write.assert_any_call("VOLT 5.5")

def test_get_measurements(mock_visa_resource):
    driver = E3642ADriver()
    driver.connect("GPIB0::5::INSTR")
    
    # Mock responses for voltage and current
    mock_visa_resource.query.side_effect = ["5.0", "0.1"]
    
    measurements = driver.get_measurements()
    
    assert measurements["1"]["voltage"] == 5.0
    assert measurements["1"]["current"] == 0.1
