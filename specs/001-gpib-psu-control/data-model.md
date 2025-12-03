# Data Model: GPIB Power Supply Control

## Entities

### 1. DeviceModel (Enum)
Represents the supported hardware types.

| Field | Type | Description |
|-------|------|-------------|
| E36313A | Enum Member | Triple Output Programmable DC Power Supply |
| E3631A | Enum Member | Triple Output DC Power Supply |
| E3642A | Enum Member | Single Output DC Power Supply |
| PPT1830 | Enum Member | Triple Output Power Supply |
| VIRTUAL | Enum Member | Software Simulation |

### 2. ChannelState (Data Class)
Represents the current state of a single output channel.

| Field | Type | Description |
|-------|------|-------------|
| id | str | Channel identifier (e.g., "1", "P6V", "P25V") |
| set_voltage | float | Target voltage setting (V) |
| set_current | float | Target current limit (A) |
| measured_voltage | float | Readback voltage (V) |
| measured_current | float | Readback current (A) |
| is_on | bool | Output state of this channel (if independent) |

### 3. InstrumentConfig (Data Class)
Configuration for a connected instrument.

| Field | Type | Description |
|-------|------|-------------|
| model | DeviceModel | The selected model |
| resource_name | str | VISA resource string (e.g., "GPIB0::5::INSTR") |
| is_connected | bool | Connection status |
| global_output | bool | Global output state (if device has master switch) |
| channels | List[ChannelState] | List of channel states |

## State Management

The application will maintain a `AppState` singleton or object containing:
- `current_config`: InstrumentConfig
- `connection_status`: Enum (DISCONNECTED, CONNECTING, CONNECTED, ERROR)
- `last_error`: str

## Validation Rules

- **Voltage/Current**: Must be positive and within the limits defined for the specific `DeviceModel`.
- **Resource Name**: Must be a valid VISA resource string format.
