"""Tests for configuration module."""

import pytest
from pydantic import ValidationError

from batch_image_resizer.core.config import (
    ImageFormat,
    ProcessingConfig,
    ResamplingFilter,
    ResizeMode,
)


class TestProcessingConfig:
    """Test suite for ProcessingConfig class."""

    def test_valid_config_creation(self) -> None:
        """Test creating a valid configuration."""
        config = ProcessingConfig(
            width=800,
            height=600,
            quality=90,
            output_format=ImageFormat.JPEG,
        )

        assert config.width == 800
        assert config.height == 600
        assert config.quality == 90
        assert config.output_format == ImageFormat.JPEG

    def test_config_with_defaults(self) -> None:
        """Test configuration with default values."""
        config = ProcessingConfig(width=800)

        assert config.width == 800
        assert config.height is None
        assert config.quality == 95  # Default
        assert config.output_format == ImageFormat.JPEG  # Default
        assert config.resize_mode == ResizeMode.FIT  # Default
        assert config.maintain_aspect is True  # Default

    def test_config_immutability(self) -> None:
        """Test that configuration is immutable."""
        config = ProcessingConfig(width=800)

        with pytest.raises(ValidationError):
            config.width = 1000  # Should raise error

    def test_invalid_width_zero(self) -> None:
        """Test that width cannot be zero."""
        with pytest.raises(ValidationError):
            ProcessingConfig(width=0)

    def test_invalid_width_negative(self) -> None:
        """Test that width cannot be negative."""
        with pytest.raises(ValidationError):
            ProcessingConfig(width=-100)

    def test_invalid_width_too_large(self) -> None:
        """Test that width cannot exceed maximum."""
        with pytest.raises(ValidationError):
            ProcessingConfig(width=70000)

    def test_invalid_quality_too_low(self) -> None:
        """Test that quality cannot be less than 1."""
        with pytest.raises(ValidationError):
            ProcessingConfig(width=800, quality=0)

    def test_invalid_quality_too_high(self) -> None:
        """Test that quality cannot exceed 100."""
        with pytest.raises(ValidationError):
            ProcessingConfig(width=800, quality=101)

    def test_validate_config_no_dimensions(self) -> None:
        """Test validation fails without dimensions."""
        config = ProcessingConfig.__new__(ProcessingConfig)
        object.__setattr__(config, "width", None)
        object.__setattr__(config, "height", None)
        object.__setattr__(config, "resize_mode", ResizeMode.FIT)

        with pytest.raises(ValueError, match="Must specify at least width or height"):
            config.validate_config()

    def test_validate_config_with_width_only(self) -> None:
        """Test validation succeeds with width only."""
        config = ProcessingConfig(width=800)
        config.validate_config()  # Should not raise

    def test_validate_config_with_height_only(self) -> None:
        """Test validation succeeds with height only."""
        config = ProcessingConfig(height=600)
        config.validate_config()  # Should not raise

    def test_all_image_formats(self) -> None:
        """Test all supported image formats."""
        formats = [
            ImageFormat.JPEG,
            ImageFormat.PNG,
            ImageFormat.WEBP,
            ImageFormat.BMP,
            ImageFormat.TIFF,
            ImageFormat.GIF,
        ]

        for fmt in formats:
            config = ProcessingConfig(width=800, output_format=fmt)
            assert config.output_format == fmt

    def test_all_resize_modes(self) -> None:
        """Test all resize modes."""
        modes = [ResizeMode.FIT, ResizeMode.FILL, ResizeMode.EXACT, ResizeMode.SCALE]

        for mode in modes:
            config = ProcessingConfig(width=800, resize_mode=mode)
            assert config.resize_mode == mode

    def test_all_resampling_filters(self) -> None:
        """Test all resampling filters."""
        filters = [
            ResamplingFilter.LANCZOS,
            ResamplingFilter.BICUBIC,
            ResamplingFilter.BILINEAR,
            ResamplingFilter.NEAREST,
        ]

        for filter_type in filters:
            config = ProcessingConfig(width=800, resampling_filter=filter_type)
            assert config.resampling_filter == filter_type
