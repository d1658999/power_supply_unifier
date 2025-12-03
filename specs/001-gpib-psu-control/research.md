# Phase 0: Research & Decisions

**Feature**: GPIB Power Supply Control GUI

## Decision 1: GUI Framework
**Decision**: **Tkinter** (with `tkinter.ttk`)
**Rationale**:
- **Compliance**: Fully adheres to Principle IV (Minimal Dependencies) as it is included in the standard library.
- **Simplicity**: Sufficient for the required UI elements (Dropdown, Buttons, Entry fields, Labels).
- **Stability**: Mature and stable on Linux.
**Alternatives Considered**:
- *PyQt6 / PySide6*: Rejected due to large dependency size and added complexity, violating Principle II (MVP) and IV for this specific simple use case.
- *Kivy / Toga*: Rejected due to non-standard look/feel or lesser maturity.

## Decision 2: Hardware Abstraction Layer
**Decision**: **Custom Driver Interface**
**Rationale**:
- We will define a `PowerSupply` abstract base class.
- Concrete classes: `E36xxDriver`, `VirtualDriver`.
- The `VirtualDriver` will implement the logic purely in Python, satisfying the "VirtualPS" requirement without needing external hardware or complex simulation configuration files.
- Allows easy unit testing of the GUI logic by injecting the `VirtualDriver`.

## Decision 3: Concurrency Model
**Decision**: **`threading` for Device Polling**
**Rationale**:
- GPIB operations are blocking.
- The GUI (Tkinter) runs in the main thread.
- To satisfy SC-002 (0.5Hz updates) without freezing the UI, polling (measure V/I) must happen in a background thread.
- We will use `queue.Queue` to pass data safely from the worker thread back to the main thread for UI updates.

## Decision 4: GPIB Library
**Decision**: **PyVISA**
**Rationale**:
- Industry standard for instrument control.
- Supports various backends (NI-VISA, linux-gpib via pyvisa-py or direct bindings).
- **Configuration**: Users will need to have appropriate system-level GPIB drivers installed (e.g., linux-gpib or NI-VISA), but the Python dependency is just `pyvisa`.

## Decision 5: Packaging Tool
**Decision**: **PyInstaller**
**Rationale**:
- Industry standard for packaging Python applications into standalone executables.
- Supports `--onefile` mode to create a single distribution artifact.
- Handles `tkinter` and `pyvisa` dependencies reliably.
- **Note**: Cross-compilation from Linux to Windows .exe is tricky/unreliable with PyInstaller. The build process will likely require running PyInstaller *on* a Windows environment (or Wine) to generate the Windows executable.
