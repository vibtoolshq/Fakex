"""Documentation inventory regression."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_documentation_manifests_cover_all_markdown():
    for folder in ("docs", "notes", "project"):
        base = ROOT / folder
        text = (base / "MANIFEST.md").read_text(encoding="utf-8")
        listed = set(re.findall(r"`([^`]+\.md)`", text))
        normalized = {value.removeprefix(folder + "/") for value in listed}
        actual = {file.relative_to(base).as_posix() for file in base.rglob("*.md")}
        assert actual <= normalized, (folder, sorted(actual - normalized))
