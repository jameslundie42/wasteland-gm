#!/usr/bin/env python
"""
Build script for creating WastelandGM executable.

Usage:
    python build.py          # Build single executable
    python build.py --clean  # Clean build artifacts first
    python build.py --test   # Test the build after creation
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path


def clean_build():
    """Remove previous build artifacts."""
    print("Cleaning build artifacts...")
    dirs_to_remove = ['build', 'dist', '__pycache__']
    files_to_remove = ['WastelandGM.exe']

    for d in dirs_to_remove:
        if Path(d).exists():
            shutil.rmtree(d)
            print(f"  Removed {d}/")

    for f in files_to_remove:
        if Path(f).exists():
            os.remove(f)
            print(f"  Removed {f}")


def check_pyinstaller():
    """Check if PyInstaller is installed."""
    try:
        import PyInstaller
        print(f"PyInstaller version: {PyInstaller.__version__}")
        return True
    except ImportError:
        print("ERROR: PyInstaller not installed.")
        print("Install it with: pip install pyinstaller")
        return False


def build_executable():
    """Build the executable using PyInstaller."""
    print("\nBuilding WastelandGM executable...")
    print("=" * 50)

    # Use the spec file for the build
    spec_file = Path(__file__).parent / "wasteland_gm.spec"

    if not spec_file.exists():
        print(f"ERROR: Spec file not found: {spec_file}")
        return False

    # Run PyInstaller
    cmd = [sys.executable, "-m", "PyInstaller", str(spec_file), "--noconfirm"]
    print(f"Running: {' '.join(cmd)}")
    print()

    result = subprocess.run(cmd)

    if result.returncode == 0:
        exe_path = Path("dist") / "WastelandGM.exe"
        if exe_path.exists():
            size_mb = exe_path.stat().st_size / (1024 * 1024)
            print()
            print("=" * 50)
            print(f"BUILD SUCCESSFUL!")
            print(f"Executable: {exe_path.absolute()}")
            print(f"Size: {size_mb:.1f} MB")
            print()
            print("IMPORTANT: Set ANTHROPIC_API_KEY environment variable before running.")
            print("Or create a .env file in the same directory as the executable.")
            return True
    else:
        print()
        print("BUILD FAILED!")
        return False


def test_build():
    """Test the built executable."""
    exe_path = Path("dist") / "WastelandGM.exe"

    if not exe_path.exists():
        print("ERROR: Executable not found. Run build first.")
        return False

    print("\nTesting executable...")
    print("(This will launch the game - press Ctrl+C to exit)")
    print()

    try:
        subprocess.run([str(exe_path)])
    except KeyboardInterrupt:
        print("\nTest interrupted.")

    return True


def main():
    args = sys.argv[1:]

    if "--clean" in args:
        clean_build()
        if len(args) == 1:
            return

    if not check_pyinstaller():
        sys.exit(1)

    if "--test" in args:
        test_build()
    else:
        if build_executable():
            print("\nTo run: dist\\WastelandGM.exe")
        else:
            sys.exit(1)


if __name__ == "__main__":
    main()
