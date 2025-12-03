# Implementation Plan: GPIB Power Supply Control GUI

**Branch**: `001-gpib-psu-control` | **Date**: 2025-12-03 | **Spec**: [specs/001-gpib-psu-control/spec.md](specs/001-gpib-psu-control/spec.md)
**Input**: Feature specification from `/specs/001-gpib-psu-control/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

The goal is to build a Python-based GUI application to control various GPIB power supply models (E36313A, E3631A, E3642A, PPT-1830) and a "VirtualPS" simulator. The app will allow users to select a model, scan for devices, set voltage/current, toggle output, and monitor readings. Communication will be handled via PyVISA. Finally, the application will be packaged as a standalone `.exe` for Windows deployment.

## Technical Context

**Language/Version**: Python 3.10+
**Primary Dependencies**: 
- `PyVISA` (GPIB communication)
- `PyVISA-py` (Simulation/Fallback)
- `tkinter` (GUI - Standard Library)
- `pyinstaller` (Packaging to .exe)
**Storage**: N/A (In-memory state only)
**Testing**: `pytest` (Unit), `pytest-mock` (Simulation testing)
**Target Platform**: Windows (Primary delivery via .exe), Linux (Dev/Test)
**Project Type**: Single Desktop Application
**Performance Goals**: GUI update rate ~0.5Hz (2s poll interval)
**Constraints**: Must run on Windows (as .exe), support legacy GPIB hardware.
**Scale/Scope**: Small scale, <5k LOC.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Pythonic & Readable**: ✅ Will use standard Python 3 features and PEP 8.
- **II. MVP & Simplicity**: ✅ Focus is on simple control loop and UI.
- **III. High Quality & Testable**: ✅ Architecture will separate UI from Logic/Hardware to ensure testability.
- **IV. Minimal Dependencies**: ✅ GUI uses standard library (Tkinter). `PyInstaller` added for mandatory Windows executable requirement (justified by deployment constraint).

## Project Structure

### Documentation (this feature)

```text
specs/001-gpib-psu-control/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output
```

### Source Code (repository root)

```text
src/
├── psu_unifier/
│   ├── __init__.py
│   ├── main.py          # Entry point
│   ├── gui/             # UI components
│   ├── models/          # Data classes
│   └── drivers/         # Hardware abstraction (GPIB/Virtual)
│
tests/
├── integration/         # Hardware/Virtual integration tests
└── unit/                # Logic/Model tests
```

**Structure Decision**: Single project package `psu_unifier`.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | | |