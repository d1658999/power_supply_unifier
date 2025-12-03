import pytest
from unittest.mock import MagicMock, patch
from src.psu_unifier.drivers.e3631a import E3631ADriver

@pytest.fixture
def mock_visa_resource():
    with patch('pyvisa.ResourceManager') as MockRM:
        mock_resource = MagicMock()
        MockRM.return_value.open_resource.return_value = mock_resource
        yield mock_resource

def test_get_channels(mock_visa_resource):
    driver = E3631ADriver()
    channels = driver.get_channels()
    assert len(channels) == 3
    assert channels[0].id == "P6V"
    assert channels[1].id == "P25V"
    assert channels[2].id == "N25V"

def test_set_voltage(mock_visa_resource):
    driver = E3631ADriver()
    driver.connect("GPIB0::5::INSTR")
    driver.set_voltage("P6V", 5.0)
    mock_visa_resource.write.assert_any_call("INST P6V")
    mock_visa_resource.write.assert_any_call("VOLT 5.0")
