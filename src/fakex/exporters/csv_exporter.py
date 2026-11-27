"""CSV exporter for flattened persona data."""

import csv
from pathlib import Path
from typing import Sequence, Union
from fakex.models import Persona


def export_csv(
    personas: Union[Persona, Sequence[Persona]],
    file_path: Union[str, Path]
) -> Path:
    """Export sequence or single persona to a flat CSV file."""
    path = Path(file_path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)

    if isinstance(personas, Persona):
        personas = [personas]

    fieldnames = [
        "id", "full_name", "first_name", "last_name", "gender",
        "birthdate", "age", "email", "phone", "username",
        "street", "city", "state_or_division", "postal_code", "country",
        "full_address", "job_title", "company", "industry", "skills", "summary",
        "photo_provider", "photo_url", "photo_local_path"
    ]

    with open(path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for p in personas:
            writer.writerow({
                "id": p.id,
                "full_name": p.full_name,
                "first_name": p.first_name,
                "last_name": p.last_name,
                "gender": p.gender,
                "birthdate": str(p.birthdate),
                "age": p.age,
                "email": p.contact.email,
                "phone": p.contact.phone,
                "username": p.contact.username,
                "street": p.address.street,
                "city": p.address.city,
                "state_or_division": p.address.state_or_division,
                "postal_code": p.address.postal_code,
                "country": p.address.country,
                "full_address": p.address.full_address,
                "job_title": p.bio.job_title,
                "company": p.bio.company,
                "industry": p.bio.industry,
                "skills": ", ".join(p.bio.skills),
                "summary": p.bio.summary,
                "photo_provider": p.photo.provider if p.photo else "",
                "photo_url": p.photo.url if p.photo else "",
                "photo_local_path": str(p.photo.local_path) if p.photo and p.photo.local_path else "",
            })

    return path

