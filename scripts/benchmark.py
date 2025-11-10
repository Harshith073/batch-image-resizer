#!/usr/bin/env python3
"""
Performance benchmarking script for Batch Image Resizer.

Measures performance across different:
- Image sizes
- Resampling filters
- Output formats
- Processing configurations
"""

import time
from pathlib import Path
from typing import List, Tuple

from PIL import Image

from batch_image_resizer.core.config import (
    ImageFormat,
    ProcessingConfig,
    ResamplingFilter,
)
from batch_image_resizer.core.processor import ImageProcessor


def create_test_images(output_dir: Path, count: int = 100) -> List[Path]:
    """Create test images for benchmarking.

    Args:
        output_dir: Directory to save test images
        count: Number of images to create

    Returns:
        List of created image paths
    """
    output_dir.mkdir(exist_ok=True)
    images = []

    for i in range(count):
        img_path = output_dir / f"test_{i:03d}.jpg"
        img = Image.new("RGB", (2000, 1500), color=(i * 2, i * 3, i * 5))
        img.save(img_path, "JPEG", quality=95)
        images.append(img_path)

    return images


def benchmark_filter(
    processor: ImageProcessor,
    input_dir: Path,
    output_dir: Path,
    filter_type: ResamplingFilter,
) -> Tuple[float, int]:
    """Benchmark a specific resampling filter.

    Args:
        processor: ImageProcessor instance
        input_dir: Input directory
        output_dir: Output directory
        filter_type: Resampling filter to test

    Returns:
        Tuple of (execution_time, images_processed)
    """
    config = ProcessingConfig(
        width=800,
        quality=90,
        output_format=ImageFormat.JPEG,
        resampling_filter=filter_type,
    )

    start = time.time()
    result = processor.batch_resize(input_dir, output_dir, config)
    elapsed = time.time() - start

    return elapsed, result.successful


def main() -> None:
    """Run benchmarks."""
    print("=" * 60)
    print("Batch Image Resizer - Performance Benchmarks")
    print("=" * 60)

    # Setup
    test_dir = Path("benchmark_data")
    input_dir = test_dir / "input"
    output_dir = test_dir / "output"

    # Create test images
    print(f"\nCreating 100 test images...")
    create_test_images(input_dir, count=100)

    processor = ImageProcessor()

    # Benchmark different filters
    filters = [
        ResamplingFilter.LANCZOS,
        ResamplingFilter.BICUBIC,
        ResamplingFilter.BILINEAR,
        ResamplingFilter.NEAREST,
    ]

    print("\nBenchmarking Resampling Filters:")
    print("-" * 60)

    results = []
    for filter_type in filters:
        test_output = output_dir / filter_type.value
        test_output.mkdir(parents=True, exist_ok=True)

        elapsed, count = benchmark_filter(processor, input_dir, test_output, filter_type)

        results.append((filter_type.value, elapsed, count))
        print(f"{filter_type.value.ljust(15)}: {elapsed:.2f}s ({count} images, {count/elapsed:.1f} img/s)")

    # Summary
    print("\n" + "=" * 60)
    print("Summary:")
    print("-" * 60)

    fastest = min(results, key=lambda x: x[1])
    slowest = max(results, key=lambda x: x[1])

    print(f"Fastest: {fastest[0]} ({fastest[1]:.2f}s)")
    print(f"Slowest: {slowest[0]} ({slowest[1]:.2f}s)")
    print(f"Speedup: {slowest[1]/fastest[1]:.2f}x")

    # Cleanup
    import shutil
    shutil.rmtree(test_dir)
    print("\nBenchmark data cleaned up.")


if __name__ == "__main__":
    main()
