"""Configuration management for image processing."""

from enum import Enum
from pathlib import Path
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class ImageFormat(str, Enum):
    """Supported image formats."""

    JPEG = "JPEG"
    PNG = "PNG"
    WEBP = "WEBP"
    BMP = "BMP"
    TIFF = "TIFF"
    GIF = "GIF"


class ResizeMode(str, Enum):
    """Image resize modes."""

    FIT = "fit"  # Fit within bounds, maintain aspect ratio
    FILL = "fill"  # Fill bounds, maintain aspect ratio, may crop
    EXACT = "exact"  # Exact dimensions, ignore aspect ratio
    SCALE = "scale"  # Scale by percentage


class ResamplingFilter(str, Enum):
    """Resampling filter algorithms."""

    LANCZOS = "lanczos"  # Highest quality, slowest
    BICUBIC = "bicubic"  # Good quality, medium speed
    BILINEAR = "bilinear"  # Fair quality, fast
    NEAREST = "nearest"  # Lowest quality, fastest


class ProcessingConfig(BaseModel):
    """Configuration for image processing operations.

    Attributes:
        width: Target width in pixels (None for auto)
        height: Target height in pixels (None for auto)
        quality: Quality for lossy formats (1-100)
        output_format: Output image format
        resize_mode: How to handle resizing
        resampling_filter: Algorithm for resampling
        maintain_aspect: Whether to maintain aspect ratio
        optimize: Whether to optimize output files
        preserve_metadata: Whether to preserve EXIF data
    """

    width: Optional[int] = Field(None, gt=0, le=65535)
    height: Optional[int] = Field(None, gt=0, le=65535)
    quality: int = Field(95, ge=1, le=100)
    output_format: ImageFormat = ImageFormat.JPEG
    resize_mode: ResizeMode = ResizeMode.FIT
    resampling_filter: ResamplingFilter = ResamplingFilter.LANCZOS
    maintain_aspect: bool = True
    optimize: bool = True
    preserve_metadata: bool = False

    @field_validator("width", "height")
    @classmethod
    def validate_dimensions(cls, v: Optional[int]) -> Optional[int]:
        """Validate dimension values."""
        if v is not None and (v < 1 or v > 65535):
            raise ValueError("Dimensions must be between 1 and 65535 pixels")
        return v

    @field_validator("quality")
    @classmethod
    def validate_quality(cls, v: int) -> int:
        """Validate quality value."""
        if v < 1 or v > 100:
            raise ValueError("Quality must be between 1 and 100")
        return v

    def validate_config(self) -> None:
        """Validate the entire configuration.

        Raises:
            ValueError: If configuration is invalid
        """
        if self.width is None and self.height is None and self.resize_mode != ResizeMode.SCALE:
            raise ValueError("Must specify at least width or height for resize operations")

    class Config:
        """Pydantic configuration."""

        frozen = True  # Make immutable
        use_enum_values = False
