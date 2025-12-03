# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['src/psu_unifier/main.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=['pyvisa_py', 'src.psu_unifier.drivers.e3642a', 'src.psu_unifier.drivers.e3631a', 'src.psu_unifier.drivers.virtual', 'src.psu_unifier.drivers.other_drivers'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='GPIB_Controller',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
