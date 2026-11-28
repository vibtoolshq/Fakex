"""Static release authorization and non-publishing workflow guards."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_release_requires_explicit_dispatch_and_qualified_artifacts():
    text = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
    assert "workflow_dispatch:" in text
    assert "\n  push:" not in text
    assert "PUBLISH_FAKEX" in text
    assert "qualification_run_id" in text
    assert "validated_sha" in text
    assert "needs: preflight" in text
    assert "qualification bundle integrity PASS" in text


def test_qualification_workflow_cannot_publish():
    text = (ROOT / ".github/workflows/production-qualification.yml").read_text(encoding="utf-8")
    for forbidden in ("twine upload", "action-gh-release", "PYPI_API_TOKEN", "contents: write", "id-token: write"):
        assert forbidden not in text
    assert "contents: read" in text
    assert "workflow_dispatch:" in text
    assert "pip-audit" in text
