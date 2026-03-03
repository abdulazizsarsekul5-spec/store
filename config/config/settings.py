"""Compatibility wrapper: delegates to root config/settings.py."""

from pathlib import Path
import runpy
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

globals().update(runpy.run_path(str(PROJECT_ROOT / "config" / "settings.py")))
