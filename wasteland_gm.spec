# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Wasteland GM.

Build with: pyinstaller wasteland_gm.spec

This creates a single executable that bundles all data files.
"""

import os
from pathlib import Path

block_cipher = None

# Get the project root
project_root = os.path.dirname(os.path.abspath(SPEC))

# Data directories to include
data_dirs = [
    ('agents', 'agents'),
    ('characters', 'characters'),
    ('data', 'data'),
    ('campaigns', 'campaigns'),
]

# Build datas list
datas = []
for src_dir, dest_dir in data_dirs:
    src_path = os.path.join(project_root, src_dir)
    if os.path.exists(src_path):
        datas.append((src_path, dest_dir))

# .env is deliberately NOT bundled: anything inside the executable can be
# extracted by whoever has a copy, so an API key there is a leaked key.
# Put .env next to the executable instead (build.py already says so).

a = Analysis(
    ['main.py'],
    pathex=[project_root],
    binaries=[],
    datas=datas,
    hiddenimports=[
        'anthropic',
        'yaml',
        'dotenv',
        'requests',
    ],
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
    name='WastelandGM',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,  # Console application
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Add icon path here if you have one: icon='path/to/icon.ico'
)
