"""
Path resolution for both development and PyInstaller bundle modes.

When running from source: uses the script directory
When running from PyInstaller bundle: uses sys._MEIPASS for bundled files,
and a user data directory for writable files (saves, settings).
"""

import sys
import os
from pathlib import Path


def get_base_path():
    """
    Get the base path for bundled data files.

    Returns the directory containing data files (agents, characters, data, etc.)
    - In development: the project root directory
    - In PyInstaller bundle: the temporary extraction directory (sys._MEIPASS)
    """
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        # Running as PyInstaller bundle
        return Path(sys._MEIPASS)
    else:
        # Running from source
        return Path(__file__).parent


def get_user_data_path():
    """
    Get the path for user-writable data (campaigns, settings, saves).

    This directory persists between runs, unlike the bundle extraction directory.
    - Windows: %APPDATA%/WastelandGM
    - Linux/Mac: ~/.wasteland-gm
    """
    if getattr(sys, 'frozen', False):
        # Running as bundle - use user's app data directory
        if sys.platform == 'win32':
            base = Path(os.environ.get('APPDATA', Path.home()))
            return base / 'WastelandGM'
        else:
            return Path.home() / '.wasteland-gm'
    else:
        # Running from source - use project directory
        return Path(__file__).parent


def get_agents_path():
    """Get path to agents directory (read-only, bundled)."""
    return get_base_path() / 'agents'


def get_characters_path():
    """Get path to characters directory (read-only bundled templates)."""
    return get_base_path() / 'characters'


def get_data_path():
    """Get path to data directory (read-only, bundled)."""
    return get_base_path() / 'data'


def get_campaigns_path():
    """Get path to campaigns directory (user-writable)."""
    path = get_user_data_path() / 'campaigns'
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_settings_path():
    """Get path to settings file (user-writable)."""
    path = get_user_data_path()
    path.mkdir(parents=True, exist_ok=True)
    return path / 'settings.yaml'


def get_saves_path():
    """Get path to saves directory (user-writable)."""
    path = get_user_data_path() / 'saves'
    path.mkdir(parents=True, exist_ok=True)
    return path


def is_bundled():
    """Check if running from PyInstaller bundle."""
    return getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS')


def init_user_directories():
    """
    Initialize user data directories and copy default files if needed.
    Called once at startup when running from bundle.
    """
    if not is_bundled():
        return

    user_data = get_user_data_path()
    user_data.mkdir(parents=True, exist_ok=True)

    # Create campaigns directory
    campaigns = get_campaigns_path()
    campaigns.mkdir(parents=True, exist_ok=True)

    # Copy sample campaign if user has none
    bundled_campaigns = get_base_path() / 'campaigns'
    if bundled_campaigns.exists():
        for campaign_file in bundled_campaigns.glob('*.yaml'):
            dest = campaigns / campaign_file.name
            if not dest.exists():
                import shutil
                shutil.copy(campaign_file, dest)
