"""Documentation inventory regression."""

import re
import tomllib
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


    metadata = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    assert metadata["requires-python"] == ">=3.11"
    assert "pillow>=13.0.0" in metadata["dependencies"]
    assert "dnspython>=2.9.2" in metadata["dependencies"]
    assert "Programming Language :: Python :: 3.10" not in metadata["classifiers"]
    for workflow in ("ci.yml", "production-qualification.yml"):
        source = (ROOT / ".github/workflows" / workflow).read_text(encoding="utf-8")
        assert 'python-version: ["3.11", "3.12"]' in source
