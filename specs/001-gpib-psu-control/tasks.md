---
description: "Task list for GPIB Power Supply Control GUI"
---

# Tasks: GPIB Power Supply Control GUI

**Input**: Design documents from `/specs/001-gpib-psu-control/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/interfaces.md, research.md

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure (src, tests, gui, drivers, models) in src/psu_unifier/
- [ ] T002 Create requirements.txt including pyvisa, pyvisa-py, pytest, pyinstaller in requirements.txt
- [ ] T003 Create basic README.md with setup instructions in README.md
- [ ] T004 [P] Configure pytest in pyproject.toml or pytest.ini
- [ ] T005 Create main application entry point stub in src/psu_unifier/main.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [ ] T006 Create Data Models (DeviceModel, ChannelState, InstrumentConfig) in src/psu_unifier/models/entities.py
- [ ] T007 Define IPowerSupply and ChannelInfo interfaces in src/psu_unifier/drivers/interface.py
- [ ] T008 [P] Implement ConnectionManager skeleton in src/psu_unifier/services/connection_manager.py
- [ ] T009 [P] Setup Tkinter main window skeleton in src/psu_unifier/gui/main_window.py
- [ ] T010 Setup basic logging configuration in src/psu_unifier/utils/logger.py
- [ ] T011 Implement State Management (AppState singleton) in src/psu_unifier/models/state.py

---

## Phase 3: User Story 1 - Select and Control Single-Channel Power Supply (Priority: P1) 🎯 MVP

**Goal**: Control a single-channel device (E3642A) to prove core communication logic.

**Independent Test**: Select E3642A (or mock), set voltage 5V, verify output.

### Tests for User Story 1
- [ ] T012 [P] [US1] Create unit tests for E3642A driver logic in tests/unit/test_e3642a.py
- [ ] T013 [P] [US1] Create integration test for single channel GUI flow in tests/integration/test_single_channel_flow.py

### Implementation for User Story 1
- [ ] T014 [P] [US1] Implement E3642ADriver (IPowerSupply) in src/psu_unifier/drivers/e3642a.py
- [ ] T015 [US1] Update ConnectionManager to support E3642A instantiation in src/psu_unifier/services/connection_manager.py
- [ ] T016 [P] [US1] Create SingleChannelControl UI component in src/psu_unifier/gui/components/single_channel.py
- [ ] T017 [US1] Integrate ConnectionManager with GUI Main Window in src/psu_unifier/gui/main_window.py
- [ ] T018 [US1] Implement polling loop (threading + queue) for voltage/current updates in src/psu_unifier/services/polling.py
- [ ] T019 [US1] Connect GUI events (Set V/I, Toggle Output) to Driver methods in src/psu_unifier/gui/main_window.py

---

## Phase 4: User Story 2 - Multi-channel Device Support (Priority: P2)

**Goal**: Support multi-channel devices (E3631A) with dynamic UI generation.

**Independent Test**: Select E3631A, verify 3 channel controls appear and work independently.

### Tests for User Story 2
- [ ] T020 [P] [US2] Create unit tests for E3631A driver logic in tests/unit/test_e3631a.py
- [ ] T021 [P] [US2] Create UI test for dynamic channel generation in tests/unit/test_gui_generation.py

### Implementation for User Story 2
- [ ] T022 [P] [US2] Implement E3631ADriver (IPowerSupply) in src/psu_unifier/drivers/e3631a.py
- [ ] T023 [P] [US2] Implement PPT1830Driver and E36313ADriver (similar multi-channel) in src/psu_unifier/drivers/other_drivers.py
- [ ] T024 [US2] Update ConnectionManager to support new multi-channel drivers in src/psu_unifier/services/connection_manager.py
- [ ] T025 [P] [US2] Refactor GUI to dynamically create ChannelControl widgets based on driver.get_channels() in src/psu_unifier/gui/main_window.py
- [ ] T026 [US2] Ensure polling loop handles multiple channels per device in src/psu_unifier/services/polling.py

---

## Phase 5: User Story 3 - Virtual Power Supply (Simulation) (Priority: P3)

**Goal**: Enable testing without hardware via "VirtualPS" mode.

**Independent Test**: Select VirtualPS, perform all actions, verify no errors and correct simulated readbacks.

### Tests for User Story 3
- [ ] T027 [P] [US3] Create unit tests for VirtualDriver logic in tests/unit/test_virtual_driver.py

### Implementation for User Story 3
- [ ] T028 [P] [US3] Implement VirtualDriver (IPowerSupply) with internal state simulation in src/psu_unifier/drivers/virtual.py
- [ ] T029 [US3] Update ConnectionManager to return VirtualDriver when "VirtualPS" selected in src/psu_unifier/services/connection_manager.py
- [ ] T030 [US3] Add "VirtualPS" to DeviceModel enum and GUI dropdown if not present in src/psu_unifier/models/entities.py

---

## Phase 6: Polish & Windows Packaging

**Purpose**: Packaging and final refinements

- [ ] T031 [P] Implement GPIB Address Scanning logic (mockable) in src/psu_unifier/services/scanner.py
- [ ] T032 Implement Error Handling (Connection Lost popup) in src/psu_unifier/gui/utils.py
- [ ] T033 Create PyInstaller spec file for single-file executable in gpib_controller.spec
- [ ] T034 Create build script (shell/batch) for generating .exe in scripts/build.sh
- [ ] T035 Update Quickstart with Windows build instructions in specs/001-gpib-psu-control/quickstart.md

---

## Dependencies & Execution Order

- **Phase 1 & 2**: Sequential, blocks everything.
- **Phase 3 (US1)**: Depends on Phase 2. Blocks MVP.
- **Phase 4 (US2)**: Depends on Phase 2. Can run parallel to US1 (except main window integration).
- **Phase 5 (US3)**: Depends on Phase 2. Can run parallel to US1/US2.
- **Phase 6**: Packaging can start anytime, but final build requires all stories.

## Implementation Strategy

### MVP First (US1)
1. Setup & Foundation
2. Implement E3642A Driver & Simple GUI
3. Verify Control Loop

### Incremental Delivery
1. Add Multi-channel support (refactor GUI to dynamic)
2. Add Virtual Driver (easier testing)
3. Final Polish & Exe Build
