#!/usr/bin/env python3
"""
Batch Image Resizer - Command Line Interface

Modern, professional CLI for batch resizing images using Click and Rich.
"""

import sys
from pathlib import Path
from typing import Optional

import click
from rich.console import Console
from rich.progress import (
    BarColumn,
    MofNCompleteColumn,
    Progress,
    SpinnerColumn,
    TextColumn,
    TimeRemainingColumn,
)
from rich.table import Table

from batch_image_resizer import __version__
from batch_image_resizer.core.config import (
    ImageFormat,
    ProcessingConfig,
    ResamplingFilter,
    ResizeMode,
)
from batch_image_resizer.core.exceptions import ImageProcessingError
from batch_image_resizer.core.processor import ImageProcessor
from batch_image_resizer.utils.logging import configure_logging
from batch_image_resizer.utils.validators import validate_directory

console = Console()


@click.group(invoke_without_command=True)
@click.option("--version", is_flag=True, help="Show version and exit")
@click.pass_context
def cli(ctx: click.Context, version: bool) -> None:
    """Batch Image Resizer - Professional-grade image processing tool.

    \b
    A powerful, fast, and user-friendly CLI for batch resizing images
    with support for multiple formats, quality settings, and modes.

    Examples:
        # Resize to width 800px, maintain aspect ratio
        batch-resize resize input/ output/ --width 800

        # Resize to fit within 1920x1080
        batch-resize resize input/ output/ --width 1920 --height 1080

        # Convert to WebP with high quality
        batch-resize resize input/ output/ --width 1200 --format WEBP --quality 90

        # Show image information
        batch-resize info input/image.jpg
    """
    if version:
        click.echo(f"Batch Image Resizer v{__version__}")
        ctx.exit()

    if ctx.invoked_subcommand is None:
        click.echo(ctx.get_help())


@cli.command()
@click.argument("input_folder", type=click.Path(exists=True, path_type=Path))
@click.argument("output_folder", type=click.Path(path_type=Path))
@click.option("-w", "--width", type=int, help="Target width in pixels")
@click.option("-h", "--height", type=int, help="Target height in pixels")
@click.option(
    "-q",
    "--quality",
    type=click.IntRange(1, 100),
    default=95,
    show_default=True,
    help="Quality for JPEG/WEBP (1-100)",
)
@click.option(
    "-f",
    "--format",
    type=click.Choice([f.value for f in ImageFormat], case_sensitive=False),
    default="JPEG",
    show_default=True,
    help="Output image format",
)
@click.option(
    "--mode",
    type=click.Choice([m.value for m in ResizeMode], case_sensitive=False),
    default="fit",
    show_default=True,
    help="Resize mode",
)
@click.option(
    "--filter",
    "resampling_filter",
    type=click.Choice([f.value for f in ResamplingFilter], case_sensitive=False),
    default="lanczos",
    show_default=True,
    help="Resampling filter algorithm",
)
@click.option(
    "--no-aspect",
    is_flag=True,
    help="Don't maintain aspect ratio (use exact mode instead)",
)
@click.option("--no-optimize", is_flag=True, help="Don't optimize output files")
@click.option("--preserve-metadata", is_flag=True, help="Preserve EXIF metadata")
@click.option("--verbose", "-v", is_flag=True, help="Enable verbose logging")
@click.option("--quiet", is_flag=True, help="Suppress progress output")
def resize(
    input_folder: Path,
    output_folder: Path,
    width: Optional[int],
    height: Optional[int],
    quality: int,
    format: str,
    mode: str,
    resampling_filter: str,
    no_aspect: bool,
    no_optimize: bool,
    preserve_metadata: bool,
    verbose: bool,
    quiet: bool,
) -> None:
    """Resize all images in INPUT_FOLDER and save to OUTPUT_FOLDER.

    \b
    INPUT_FOLDER: Directory containing images to resize
    OUTPUT_FOLDER: Directory to save resized images

    \b
    Examples:
        batch-resize resize photos/ output/ --width 800
        batch-resize resize photos/ output/ -w 1920 -h 1080 -q 90 -f PNG
        batch-resize resize photos/ output/ -w 500 --mode exact --no-aspect
    """
    # Configure logging
    log_level = "DEBUG" if verbose else "INFO"
    configure_logging(level=log_level, json_logs=False)

    # Validate inputs
    try:
        input_folder = validate_directory(input_folder, must_exist=True)
        output_folder.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        sys.exit(1)

    # Check dimensions
    if not width and not height:
        console.print("[bold red]Error:[/bold red] Must specify at least --width or --height")
        sys.exit(1)

    # Create configuration
    try:
        config = ProcessingConfig(
            width=width,
            height=height,
            quality=quality,
            output_format=ImageFormat(format.upper()),
            resize_mode=ResizeMode(mode.lower()),
            resampling_filter=ResamplingFilter(resampling_filter.lower()),
            maintain_aspect=not no_aspect,
            optimize=not no_optimize,
            preserve_metadata=preserve_metadata,
        )
        config.validate_config()
    except Exception as e:
        console.print(f"[bold red]Configuration Error:[/bold red] {e}")
        sys.exit(1)

    # Display configuration
    if not quiet:
        _display_config(input_folder, output_folder, config)

    # Process images
    processor = ImageProcessor()

    try:
        if quiet:
            # No progress display
            result = processor.batch_resize(input_folder, output_folder, config)
        else:
            # Rich progress display
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(),
                MofNCompleteColumn(),
                TextColumn("•"),
                TimeRemainingColumn(),
                console=console,
            ) as progress:
                task = progress.add_task("[cyan]Processing images...", total=None)

                def progress_callback(current: int, total: int, filename: str) -> None:
                    if progress.tasks[task].total is None:
                        progress.update(task, total=total)
                    progress.update(
                        task,
                        completed=current,
                        description=f"[cyan]Processing:[/cyan] {filename[:40]}",
                    )

                result = processor.batch_resize(
                    input_folder, output_folder, config, progress_callback
                )

        # Display results
        _display_results(result, output_folder)

        # Exit with appropriate code
        sys.exit(0 if result.failed == 0 else 1)

    except ImageProcessingError as e:
        console.print(f"\n[bold red]Processing Error:[/bold red] {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Interrupted by user[/yellow]")
        sys.exit(130)
    except Exception as e:
        console.print(f"\n[bold red]Unexpected Error:[/bold red] {e}")
        if verbose:
            console.print_exception()
        sys.exit(1)


@cli.command()
@click.argument("image_path", type=click.Path(exists=True, path_type=Path))
def info(image_path: Path) -> None:
    """Display information about an image file.

    \b
    IMAGE_PATH: Path to image file

    Example:
        batch-resize info photo.jpg
    """
    processor = ImageProcessor()
    image_info = processor.get_image_info(image_path)

    if not image_info:
        console.print(f"[bold red]Error:[/bold red] Could not read image: {image_path}")
        sys.exit(1)

    # Create info table
    table = Table(title=f"Image Info: {image_path.name}", show_header=False)
    table.add_column("Property", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("File", str(image_path))
    table.add_row("Format", image_info["format"] or "Unknown")
    table.add_row("Mode", image_info["mode"])
    table.add_row("Dimensions", f"{image_info['width']} x {image_info['height']} px")
    table.add_row("File Size", f"{image_info['file_size_mb']:.2f} MB")

    console.print(table)


def _display_config(input_folder: Path, output_folder: Path, config: ProcessingConfig) -> None:
    """Display configuration summary."""
    console.print("\n[bold cyan]═══ Batch Image Resizer ═══[/bold cyan]\n")

    table = Table(show_header=False, box=None)
    table.add_column("Setting", style="cyan")
    table.add_column("Value", style="white")

    table.add_row("Input", str(input_folder))
    table.add_row("Output", str(output_folder))
    table.add_row("Size", f"{config.width or 'auto'} x {config.height or 'auto'} px")
    table.add_row("Mode", config.resize_mode.value)
    table.add_row("Format", config.output_format.value)
    table.add_row("Quality", str(config.quality))
    table.add_row("Filter", config.resampling_filter.value)
    table.add_row("Aspect Ratio", "Maintained" if config.maintain_aspect else "Ignored")
    table.add_row("Optimize", "Yes" if config.optimize else "No")

    console.print(table)
    console.print()


def _display_results(result, output_folder: Path) -> None:
    """Display processing results."""
    console.print()

    if result.successful == result.total:
        console.print(f"[bold green]✓ Success![/bold green]")
    else:
        console.print(f"[bold yellow]⚠ Completed with errors[/bold yellow]")

    # Results table
    table = Table(show_header=False, box=None)
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="white")

    table.add_row("Total Images", str(result.total))
    table.add_row("Successful", f"[green]{result.successful}[/green]")
    table.add_row("Failed", f"[red]{result.failed}[/red]" if result.failed > 0 else "0")
    table.add_row("Success Rate", f"{result.success_rate:.1f}%")
    table.add_row("Output Location", str(output_folder))

    console.print(table)

    # Show errors if any
    if result.errors:
        console.print(f"\n[bold red]Errors ({len(result.errors)}):[/bold red]")
        for error in result.errors[:10]:  # Show first 10 errors
            console.print(f"  [red]•[/red] {error}")
        if len(result.errors) > 10:
            console.print(f"  [dim]... and {len(result.errors) - 10} more[/dim]")


def main() -> None:
    """Main CLI entry point."""
    cli()


if __name__ == "__main__":
    main()
