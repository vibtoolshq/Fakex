"""JSON exporter for persona lists."""

import json
from collections.abc import Sequence
from pathlib import Path

from fakex.models import Persona


def export_json(
    personas: Persona | Sequence[Persona],
    file_path: str | Path,
    indent: int = 2
) -> Path:
    """Export sequence or single persona to a formatted JSON file."""
    path = Path(file_path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)

    if isinstance(personas, Persona):
        personas = [personas]

    data = [p.model_dump(mode="json") for p in personas]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)

    return path

