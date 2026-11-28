"""Main Typer CLI application for Fakex."""

import asyncio
from pathlib import Path
from typing import Optional

import typer
from rich.progress import (
    BarColumn,
    Progress,
    SpinnerColumn,
    TaskProgressColumn,
    TextColumn,
)

from fakex import __version__
from fakex.async_engine import AsyncFakex
from fakex.cli.display import console, render_preview_table
from fakex.engine import Fakex
from fakex.exporters import export_csv, export_json, export_sqlite

app = typer.Typer(
    name="fakex",
    help="🎭 The Ultimate Mock Persona & Bio-Data Generator",
    add_completion=False,
    context_settings={"help_option_names": ["-h", "--help"]},
)


def version_callback(value: bool):
    """Callback for top-level --version and -v flags (BUG-15)."""
    if value:
        console.print(f"[bold cyan]Fakex[/bold cyan] version [bold green]{__version__}[/bold green] 🎭⚡")
        raise typer.Exit()


@app.callback()
def main(
    # Retain Optional for the declared Typer >=0.9 compatibility range.
    version: Optional[bool] = typer.Option(  # noqa: UP045
        None,
        "--version",
        "-v",
        help="Show Fakex version and exit.",
        callback=version_callback,
        is_eager=True,
    ),
):
    """🎭 Fakex - The Ultimate Mock Persona & Bio-Data Generator."""


@app.command(name="version")
def version_command():
    """Print Fakex version and engine info."""
    console.print(f"[bold cyan]Fakex[/bold cyan] version [bold green]{__version__}[/bold green] 🎭⚡")


@app.command(name="gui")
def gui_command():
    """Launch the interactive Fakex Studio Desktop GUI."""
    console.print("[bold green]Starting Fakex Studio GUI...[/bold green] 🎭")
    try:
        from fakex.gui import main as launch_gui
        launch_gui()
    # GUI launch is an optional CLI boundary; report every launch failure as before.
    except Exception as e:  # noqa: BLE001
        console.print(f"[bold red]Failed to launch GUI:[/bold red] {e}")


@app.command(name="locales")
def locales_command():
    """List recommended and supported locales."""
    console.print("[bold yellow]Supported Key Locales:[/bold yellow]")
    console.print(" • [bold cyan]bn_BD[/bold cyan]: Bangladesh (Custom operator prefixes, real division/postal codes)")
    console.print(" • [bold cyan]en_US[/bold cyan]: United States")
    console.print(" • [bold cyan]en_GB[/bold cyan]: United Kingdom")
    console.print(" • [bold cyan]hi_IN[/bold cyan]: India")
    console.print(" • [bold cyan]de_DE[/bold cyan]: Germany")
    console.print(" • [bold cyan]ja_JP[/bold cyan]: Japan")
    console.print(" • Any valid Faker locale code is supported.\n")


@app.command(name="generate")
def generate_command(
    count: int = typer.Option(1, "--count", "-c", help="Total personas to generate"),
    locale: str = typer.Option("en_US", "--locale", "-l", help="Locale code (e.g. bn_BD, en_US)"),
    gender: str = typer.Option("random", "--gender", "-g", help="Gender filter (male/female/random)"),
    min_age: int = typer.Option(18, "--min-age", help="Minimum age"),
    max_age: int = typer.Option(65, "--max-age", help="Maximum age"),
    photo: str = typer.Option("none", "--photo", "-p", help="Photo provider (none, real, ai, dice, pravatar)"),
    # Typer requires these OptionInfo defaults to retain the existing CLI contract.
    photo_dir: Path = typer.Option(Path("./downloads/photos"), "--photo-dir", help="Directory to save photos"),  # noqa: B008
    output: Optional[Path] = typer.Option(None, "--output", "-o", help="Output file path (.json, .csv, or .sqlite/.db database)"),  # noqa: B008, UP045
    preview: bool = typer.Option(True, "--preview/--no-preview", help="Show Rich preview table"),
    crop_circle: bool = typer.Option(False, "--crop-circle", help="Auto-crop downloaded photos into transparent circular PNG avatars"),
    seed: Optional[int] = typer.Option(None, "--seed", "-s", help="Seed for deterministic output"),  # noqa: UP045
):
    """Generate mock personas with bio-data and optional profile pictures."""
    # 1. Validate count boundary
    if count <= 0:
        console.print("[bold red]Error: --count must be at least 1.[/bold red]")
        raise typer.Exit(code=1)

    # 2. Normalize and clamp age boundaries
    lower_age = max(0, min(min_age, max_age))
    upper_age = min(120, max(min_age, max_age))
    resolved_age_range = (lower_age, upper_age)

    # 3. Validate and resolve photo directory
    resolved_photo_dir = Path(photo_dir).expanduser().resolve()

    # 4. Validate output path if provided
    resolved_output: Path | None = None
    if output:
        resolved_output = Path(output).expanduser().resolve()
        if resolved_output.is_dir():
            console.print(
                f"[bold red]Error: --output '{output}' is an existing directory. "
                "Please specify a target file path (e.g. personas.json, personas.csv, or personas.sqlite).[/bold red]"
            )
            raise typer.Exit(code=1)

    console.print(f"[bold green]Starting Fakex Persona Generator[/bold green] (Locale: [cyan]{locale}[/cyan], Count: [magenta]{count}[/magenta])...")

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
        console=console,
    ) as progress:
        task = progress.add_task("[cyan]Generating personas...", total=count)

        if photo.lower() in ("none", ""):
            # High speed synchronous generation
            engine = Fakex(locale=locale, seed=seed)
            personas = []
            for p in engine.stream_personas(
                count=count,
                gender=gender,
                age_range=resolved_age_range,
                photo_source="none",
                download_dir=resolved_photo_dir,
                crop_circle=crop_circle,
            ):
                personas.append(p)
                progress.advance(task, 1)
        else:
            # Async parallel photo downloads (DEF-08: crop_circle passed directly to engine)
            async def run_async():
                afx = AsyncFakex(locale=locale, seed=seed)
                return await afx.generate_batch(
                    count=count,
                    gender=gender,
                    age_range=resolved_age_range,
                    photo_source=photo,
                    download_dir=resolved_photo_dir,
                    crop_circle=crop_circle,
                )

            personas = asyncio.run(run_async())
            progress.update(task, completed=count)

    console.print(f"\n[bold green]✔ Successfully generated {len(personas)} persona(s).[/bold green]")

    # Terminal preview
    if preview and personas:
        render_preview_table(personas, title=f"Fakex Personas ({locale})")

    # File export
    if resolved_output:
        suffix = resolved_output.suffix.lower()
        if suffix == ".csv":
            saved_path = export_csv(personas, resolved_output)
            console.print(f"[bold cyan]✔ CSV Exported:[/bold cyan] {saved_path}")
        elif suffix in (".db", ".sqlite", ".sqlite3"):
            saved_path = export_sqlite(personas, resolved_output)
            console.print(f"[bold cyan]✔ SQLite Database Seeded:[/bold cyan] {saved_path}")
        else:
            saved_path = export_json(personas, resolved_output)
            console.print(f"[bold cyan]✔ JSON Exported:[/bold cyan] {saved_path}")


if __name__ == "__main__":
    app()

