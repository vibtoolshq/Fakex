"""Rich terminal display helpers for Fakex CLI."""

from collections.abc import Sequence
from typing import IO, cast

from rich.console import Console
from rich.table import Table

from fakex.models import Persona


class _EncodingSafeStream:
    """Escape only characters the underlying text stream cannot encode."""

    def __init__(self, stream: IO[str]):
        self._stream = stream

    def __getattr__(self, name: str):
        return getattr(self._stream, name)

    def write(self, text: str) -> int:
        encoding = self._stream.encoding
        if encoding:
            try:
                text.encode(encoding)
            except UnicodeEncodeError:
                text = text.encode(encoding, errors="backslashreplace").decode(encoding)
        return self._stream.write(text)


class _EncodingSafeConsole(Console):
    """Keep Rich's dynamic stream selection and rendering behavior intact."""

    @Console.file.getter
    def file(self) -> IO[str]:
        stream = super().file
        if not getattr(stream, "encoding", None):
            return stream
        return cast(IO[str], _EncodingSafeStream(stream))


console = _EncodingSafeConsole()


def render_preview_table(personas: Sequence[Persona], title: str = "Generated Personas Preview"):
    """Render a clean, colorful Rich table preview of personas."""
    table = Table(title=title, header_style="bold cyan", border_style="dim")

    table.add_column("Full Name", style="bold white")
    table.add_column("Gender / Age", style="magenta")
    table.add_column("Phone", style="green")
    table.add_column("Email", style="blue")
    table.add_column("City / Country", style="yellow")
    table.add_column("Job Title", style="cyan")
    table.add_column("Photo Path", style="dim")

    for p in personas[:10]:  # Cap preview at 10 for clean terminal display
        photo_display = str(p.photo.local_path.name) if p.photo and p.photo.local_path else "-"
        table.add_row(
            p.full_name,
            f"{p.gender.capitalize()} ({p.age})",
            p.contact.phone,
            p.contact.email,
            f"{p.address.city}, {p.address.country}",
            p.bio.job_title,
            photo_display
        )

    console.print(table)
    if len(personas) > 10:
        console.print(f"[dim](... and {len(personas) - 10} more rows)[/dim]\n")

