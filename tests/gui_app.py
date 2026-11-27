"""Fakex Studio - Production-Grade Compact QA Test App Launcher.

This launcher boots the compact, grid-structured Fakex Studio GUI application
for live interactive QA verification, visual inspection, and batch seeding.
"""

from pathlib import Path
import sys

# Ensure 'src' is available in sys.path
CURRENT_DIR = Path(__file__).resolve().parent
ROOT_DIR = CURRENT_DIR.parent
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from fakex.gui import main  # noqa: E402

if __name__ == "__main__":
    main()
