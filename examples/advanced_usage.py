#!/usr/bin/env python3
"""
Advanced usage example for Batch Image Resizer.

This example demonstrates advanced features including:
- Multiple resize modes
- Format conversion
- EXIF metadata preservation
- Custom resampling filters
"""

from pathlib import Path

from batch_image_resizer.core.config import (
    ImageFormat,
    ProcessingConfig,
    ResamplingFilter,
    ResizeMode,
)
from batch_image_resizer.core.processor import ImageProcessor
from batch_image_resizer.utils.logging import configure_logging


def resize_for_web() -> None:
    """Resize images optimized for web."""
    print("Resizing for web...")

    processor = ImageProcessor()
    config = ProcessingConfig(
        width=1920,
        height=1080,
        quality=85,
        output_format=ImageFormat.WEBP,  # Modern format
        resize_mode=ResizeMode.FIT,  # Fit within bounds
        optimize=True,
    )

    result = processor.batch_resize(
        Path("photos"), Path("web_photos"), config
    )
    print(f"Web: {result.successful}/{result.total} images processed")


def create_thumbnails() -> None:
    """Create thumbnail versions."""
    print("Creating thumbnails...")

    processor = ImageProcessor()
    config = ProcessingConfig(
        width=300,
        height=300,
        quality=80,
        output_format=ImageFormat.JPEG,
        resize_mode=ResizeMode.FILL,  # Fill and crop
        resampling_filter=ResamplingFilter.BICUBIC,
    )

    result = processor.batch_resize(
        Path("photos"), Path("thumbnails"), config
    )
    print(f"Thumbnails: {result.successful}/{result.total} images processed")


def preserve_quality() -> None:
    """Resize with maximum quality preservation."""
    print("Resizing with quality preservation...")

    processor = ImageProcessor()
    config = ProcessingConfig(
        width=3000,
        quality=100,
        output_format=ImageFormat.PNG,  # Lossless
        resampling_filter=ResamplingFilter.LANCZOS,  # Best quality
        preserve_metadata=True,  # Keep EXIF
        optimize=False,  # Don't compress
    )

    result = processor.batch_resize(
        Path("photos"), Path("high_quality"), config
    )
    print(f"High Quality: {result.successful}/{result.total} images processed")


def main() -> None:
    """Run all examples."""
    # Configure logging
    configure_logging(level="INFO", json_logs=False)

    # Run different resize scenarios
    resize_for_web()
    create_thumbnails()
    preserve_quality()


if __name__ == "__main__":
    main()
