#!/bin/bash
echo "Building Windows Executable..."
# This script assumes it's running in an environment (Linux/Wine) where pyinstaller is available
# and configured for Windows output, or just standard pyinstaller if running ON Windows.

# If running on Linux for Linux build:
# pyinstaller gpib_controller.spec

# If cross-compiling (hard with PyInstaller), usually better to run this on Windows.
pyinstaller gpib_controller.spec

echo "Build complete. Check dist/ directory."
