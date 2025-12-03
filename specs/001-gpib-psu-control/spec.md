# Feature Specification: GPIB Power Supply Control GUI

**Feature Branch**: `001-gpib-psu-control`  
**Created**: 2025-12-03  
**Status**: Draft  
**Input**: User description: "we hope we have a tool that has GUI to control some equipments by GPIB: 'E36313A', 'E3631A', 'E3642A', 'VirtualPS', 'PPT-1830'. The functions we want are setting 'voltage', 'Current', and we also can read 'voltage' and 'current'.Moreover, we can turn on and turn off them, and we also select which equipment we are controlling by the drop-down list. If the equipment has multichannel for itself, please also show them in advance no matter that we activate them."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Select and Control Single-Channel Power Supply (Priority: P1)

As a lab technician, I want to select a specific power supply model and control its voltage/current output via a GUI so that I can safely power my device under test without manually operating the instrument front panel.

**Why this priority**: This is the core functionality. Controlling a basic single-channel device proves the communication and control logic works.

**Independent Test**: Can be tested with a single supported device (e.g., E3642A) or the VirtualPS. Verify voltage set on GUI appears on device, and reading on device appears on GUI.

**Acceptance Scenarios**:

1. **Given** the application is open and "E3642A" is selected from the dropdown, **When** I enter "5.0" into the Voltage Set field and click "Set", **Then** the connected power supply output voltage changes to 5.0V.
2. **Given** the power supply output is OFF, **When** I click the "Output ON" toggle, **Then** the power supply output turns ON.
3. **Given** the power supply is measuring 0.5A current, **When** the GUI updates (polls), **Then** the "Measured Current" display shows "0.5A".

---

### User Story 2 - Multi-channel Device Support (Priority: P2)

As a user, I want to see all available channels for a multi-channel power supply immediately upon selection, so that I can configure multiple rails (e.g., +6V, +25V, -25V) simultaneously.

**Why this priority**: Essential for devices like E3631A which are useless if only one channel is accessible. Matches the specific user request to "show them in advance".

**Independent Test**: Connect a multi-channel device (e.g., E3631A). Select it in GUI. Verify UI expands to show controls for P6V, P25V, N25V (or equivalent channels).

**Acceptance Scenarios**:

1. **Given** I select "E3631A" (a triple output supply), **When** the device initializes, **Then** the GUI displays three distinct control sections (one for each channel).
2. **Given** the multi-channel view is active, **When** I change voltage on Channel 1, **Then** only Channel 1 on the device is affected.
3. **Given** the device is selected, **When** the output is currently OFF, **Then** all channel controls are still visible and editable.

---

### User Story 3 - Virtual Power Supply (Simulation) (Priority: P3)

As a developer or user without hardware, I want to select "VirtualPS" to simulate a power supply, so that I can test the GUI workflow and logic without physical GPIB equipment.

**Why this priority**: Enables development and testing when hardware is unavailable. Validates the "VirtualPS" requirement.

**Independent Test**: Select "VirtualPS". Perform all control actions. Verify GUI behaves as if connected to real hardware (no errors, values update).

**Acceptance Scenarios**:

1. **Given** "VirtualPS" is selected, **When** I set Voltage to 12V and turn Output ON, **Then** the "Measured Voltage" reads back 12V (simulated) and no GPIB errors occur.

### Edge Cases

- What happens when the GPIB connection is lost during operation?
- How does the system handle entering a voltage value outside the device's supported range (e.g., 100V on a 20V supply)?
- What happens if the selected model does not match the physically connected device?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow the user to select the power supply model from a dropdown list containing: 'E36313A', 'E3631A', 'E3642A', 'VirtualPS', 'PPT-1830'.
- **FR-002**: System MUST allow the user to set the Target Voltage and Target Current limit for each available channel.
- **FR-003**: System MUST display the Measured Voltage and Measured Current for each available channel.
- **FR-004**: System MUST allow the user to toggle the Output State (ON/OFF) for the device (or individual channels if device supports independent switching).
- **FR-005**: System MUST communicate with hardware via a GPIB interface using PyVISA and NI-VISA (or PyVISA-py for simulation/pure python fallback).
- **FR-006**: System MUST display all channels associated with the selected model immediately upon selection, regardless of the output state.
- **FR-007**: System MUST provide a visual indication of the connection status (Connected/Disconnected).
- **FR-008**: System MUST automatically scan connected GPIB addresses and attempt to identify the instrument when a "Scan/Connect" action is triggered, matching the found device to the selected model or suggesting a match.

### Key Entities

- **PowerSupplyModel**: Represents the supported hardware types (E3631A, etc.) and their capabilities (channels, ranges).
- **Channel**: Represents a single output rail (Voltage Set, Current Set, Voltage Read, Current Read).
- **InstrumentConnection**: Manages the GPIB communication session using PyVISA.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: User can connect to a supported PSU and toggle output in under 10 seconds.
- **SC-002**: Measured voltage/current readings update on the GUI at least once every 2 seconds (0.5Hz refresh rate) while connected.
- **SC-003**: 100% of supported models (E36313A, E3631A, E3642A, VirtualPS, PPT-1830) can be selected and show their correct channel configuration in the UI.
- **SC-004**: The VirtualPS mode allows full UI walkthrough without any GPIB hardware errors.
