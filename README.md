# GPIB Power Supply Control GUI

A Python-based GUI application to control various GPIB power supply models (E36313A, E3631A, E3642A, PPT-1830) and a "VirtualPS" simulator.

## Setup

1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python3 -m src.psu_unifier.main
   ```

## Testing

Run unit tests:
```bash
pytest tests/unit
```

## Building for Windows

See `specs/001-gpib-psu-control/quickstart.md` for detailed instructions.