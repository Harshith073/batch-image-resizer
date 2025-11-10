#!/usr/bin/env python3
"""
Basic usage example for Batch Image Resizer.

This example demonstrates how to use the ImageProcessor class
programmatically for batch image resizing.
"""

from pathlib import Path

from batch_image_resizer.core.config import ImageFormat, ProcessingConfig
from batch_image_resizer.core.processor import ImageProcessor


def main() -> None:
    """Main example function."""
    # Create processor instance
    processor = ImageProcessor()

    # Define input and output directories
    input_folder = Path("input_images")
    output_folder = Path("output_images")

    # Create configuration
    config = ProcessingConfig(
        width=1200,  # Target width
        height=None,  # Auto-calculate height
        quality=90,  # High quality
        output_format=ImageFormat.JPEG,  # Convert to JPEG
        maintain_aspect=True,  # Keep aspect ratio
        optimize=True,  # Optimize file size
    )

    # Optional: Define progress callback
    def progress_callback(current: int, total: int, filename: str) -> None:
        print(f"Processing {current}/{total}: {filename}")

    # Perform batch resize
    result = processor.batch_resize(
        input_folder=input_folder,
        output_folder=output_folder,
        config=config,
        progress_callback=progress_callback,
    )

    # Display results
    print(f"\nResults:")
    print(f"  Total: {result.total}")
    print(f"  Successful: {result.successful}")
    print(f"  Failed: {result.failed}")
    print(f"  Success Rate: {result.success_rate:.1f}%")

    if result.errors:
        print(f"\nErrors:")
        for error in result.errors:
            print(f"  - {error}")


if __name__ == "__main__":
    main()
