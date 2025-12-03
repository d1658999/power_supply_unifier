# Quickstart: GPIB Power Supply Control

## Prerequisites

- **OS**: Linux
- **Python**: 3.10+
- **Hardware**: 
  - Supported GPIB Adapter (e.g., NI-GPIB-USB-HS or generic Linux-GPIB compatible)
  - Supported Power Supply (E36313A, E3631A, E3642A, PPT-1830)
- **Drivers**:
  - `linux-gpib` (kernel modules) OR NI-VISA drivers installed on the system.

## Installation

1.  **Clone the repository**:
    ```bash
    git clone [repo_url]
    cd power_supply_unifier
    ```

2.  **Set up Python Environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
    *(Note: `requirements.txt` should include `pyvisa`, `pyvisa-py`, `pytest`)*

## Running the Application

1.  **Start the GUI**:
    ```bash
    python3 -m src.psu_unifier.main
    ```

2.  **Using Virtual Mode (No Hardware)**:
    - Select "VirtualPS" from the Model Dropdown.
    - Leave "Address" blank or default.
    - Click "Connect".
    - You can now control the simulated voltage/current.

3.  **Using Real Hardware**:
    - Ensure your GPIB adapter is connected and recognized (`lsgpib` or `ls /dev/gpib*`).
    - Select your PSU Model (e.g., "E3631A").
    - Click "Scan" to find the address OR enter it manually (e.g., `GPIB0::5::INSTR`).
    - Click "Connect".

## Development & Testing

- **Run Unit Tests**:
    ```bash
    pytest tests/unit
    ```
- **Run Integration Tests (Virtual)**:
    ```bash
    pytest tests/integration
    ```

## Building for Windows (.exe)

The application must be packaged for Windows. Since PyInstaller packages the local Python interpreter, this step **must** ideally be run on a Windows machine (or a properly configured Wine environment).

1.  **Install PyInstaller**:
    ```bash
    pip install pyinstaller
    ```

2.  **Build**:
    ```bash
    pyinstaller --onefile --noconsole --name "GPIB_Controller" src/psu_unifier/main.py
    ```

3.  **Output**:
    The executable will be in the `dist/` folder: `dist/GPIB_Controller.exe`.
