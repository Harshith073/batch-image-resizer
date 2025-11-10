"""Pytest configuration and fixtures for testing."""

import shutil
from pathlib import Path
from typing import Generator

import pytest
from PIL import Image

from batch_image_resizer.core.config import ImageFormat, ProcessingConfig


@pytest.fixture
def temp_dir(tmp_path: Path) -> Generator[Path, None, None]:
    """Create a temporary directory for tests.

    Args:
        tmp_path: Pytest tmp_path fixture

    Yields:
        Path to temporary directory
    """
    yield tmp_path
    # Cleanup is automatic with tmp_path


@pytest.fixture
def sample_image(temp_dir: Path) -> Path:
    """Create a sample test image.

    Args:
        temp_dir: Temporary directory fixture

    Returns:
        Path to created test image
    """
    image_path = temp_dir / "test_image.jpg"
    img = Image.new("RGB", (800, 600), color=(255, 0, 0))
    img.save(image_path, "JPEG", quality=95)
    return image_path


@pytest.fixture
def sample_images(temp_dir: Path) -> Path:
    """Create multiple sample test images in a directory.

    Args:
        temp_dir: Temporary directory fixture

    Returns:
        Path to directory containing test images
    """
    input_dir = temp_dir / "input"
    input_dir.mkdir()

    # Create various format images
    formats = [
        ("test1.jpg", "RGB", (800, 600), "JPEG"),
        ("test2.png", "RGBA", (1024, 768), "PNG"),
        ("test3.webp", "RGB", (640, 480), "WEBP"),
        ("test4.bmp", "RGB", (400, 300), "BMP"),
    ]

    for filename, mode, size, format_name in formats:
        img = Image.new(mode, size, color=(255, 128, 0))
        img.save(input_dir / filename, format_name)

    # Create subdirectory with images
    subdir = input_dir / "subdir"
    subdir.mkdir()
    img = Image.new("RGB", (600, 400), color=(0, 255, 0))
    img.save(subdir / "test5.jpg", "JPEG")

    return input_dir


@pytest.fixture
def basic_config() -> ProcessingConfig:
    """Create a basic processing configuration.

    Returns:
        ProcessingConfig instance
    """
    return ProcessingConfig(
        width=400,
        height=None,
        quality=85,
        output_format=ImageFormat.JPEG,
    )


@pytest.fixture
def output_dir(temp_dir: Path) -> Path:
    """Create an output directory for tests.

    Args:
        temp_dir: Temporary directory fixture

    Returns:
        Path to output directory
    """
    output = temp_dir / "output"
    output.mkdir()
    return output
