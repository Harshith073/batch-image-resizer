"""
Image processing module for batch resizing images.

Handles image resizing while maintaining aspect ratio, format conversion,
quality settings, and provides comprehensive error handling and logging.
"""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, List, Optional, Tuple

import structlog
from PIL import Image

from batch_image_resizer.core.config import (
    ImageFormat,
    ProcessingConfig,
    ResamplingFilter,
    ResizeMode,
)
from batch_image_resizer.core.exceptions import (
    ImageProcessingError,
    UnsupportedFormatError,
)

logger = structlog.get_logger(__name__)


@dataclass
class ProcessingResult:
    """Result of a batch processing operation.

    Attributes:
        total: Total number of files processed
        successful: Number of successfully processed files
        failed: Number of failed files
        errors: List of error messages
    """

    total: int
    successful: int
    failed: int
    errors: List[str]

    @property
    def success_rate(self) -> float:
        """Calculate success rate as percentage."""
        return (self.successful / self.total * 100) if self.total > 0 else 0.0


class ImageProcessor:
    """Handles batch image processing operations with enterprise-grade features.

    This class provides comprehensive image processing capabilities including:
    - Multiple resize modes (fit, fill, exact, scale)
    - Format conversion with optimization
    - Quality control for lossy formats
    - Batch processing with progress tracking
    - Comprehensive error handling and logging
    - EXIF metadata preservation
    """

    # Supported image formats with file extensions
    SUPPORTED_FORMATS = {
        ImageFormat.JPEG: [".jpg", ".jpeg"],
        ImageFormat.PNG: [".png"],
        ImageFormat.WEBP: [".webp"],
        ImageFormat.BMP: [".bmp"],
        ImageFormat.TIFF: [".tiff", ".tif"],
        ImageFormat.GIF: [".gif"],
    }

    # Mapping of resampling filters
    RESAMPLING_FILTERS = {
        ResamplingFilter.LANCZOS: Image.Resampling.LANCZOS,
        ResamplingFilter.BICUBIC: Image.Resampling.BICUBIC,
        ResamplingFilter.BILINEAR: Image.Resampling.BILINEAR,
        ResamplingFilter.NEAREST: Image.Resampling.NEAREST,
    }

    @staticmethod
    def get_supported_extensions() -> List[str]:
        """Get list of all supported file extensions.

        Returns:
            List of supported extensions including dot (e.g., ['.jpg', '.png'])
        """
        extensions = []
        for exts in ImageProcessor.SUPPORTED_FORMATS.values():
            extensions.extend(exts)
        return extensions

    @staticmethod
    def is_supported_image(file_path: Path) -> bool:
        """Check if a file is a supported image format.

        Args:
            file_path: Path to the file to check

        Returns:
            True if file extension is supported, False otherwise
        """
        ext = file_path.suffix.lower()
        return ext in ImageProcessor.get_supported_extensions()

    @staticmethod
    def calculate_new_dimensions(
        original_size: Tuple[int, int],
        config: ProcessingConfig,
    ) -> Tuple[int, int]:
        """Calculate new dimensions based on configuration.

        Args:
            original_size: Original (width, height) of image
            config: Processing configuration

        Returns:
            Tuple of (new_width, new_height)

        Raises:
            ValueError: If configuration is invalid
        """
        orig_width, orig_height = original_size

        if config.resize_mode == ResizeMode.EXACT:
            return (config.width or orig_width, config.height or orig_height)

        if config.resize_mode == ResizeMode.FIT:
            # Fit within bounds, maintain aspect ratio
            if config.width and config.height:
                ratio = min(config.width / orig_width, config.height / orig_height)
            elif config.width:
                ratio = config.width / orig_width
            elif config.height:
                ratio = config.height / orig_height
            else:
                return original_size

            return (int(orig_width * ratio), int(orig_height * ratio))

        if config.resize_mode == ResizeMode.FILL:
            # Fill bounds, maintain aspect ratio, may crop
            if config.width and config.height:
                ratio = max(config.width / orig_width, config.height / orig_height)
                return (int(orig_width * ratio), int(orig_height * ratio))
            else:
                raise ValueError("FILL mode requires both width and height")

        return original_size

    @staticmethod
    def convert_rgba_to_rgb(img: Image.Image, output_format: ImageFormat) -> Image.Image:
        """Convert RGBA image to RGB for formats that don't support transparency.

        Args:
            img: PIL Image object
            output_format: Target output format

        Returns:
            Converted image (RGB) or original if conversion not needed
        """
        if output_format == ImageFormat.JPEG and img.mode in ("RGBA", "LA", "P"):
            # Create white background
            background = Image.new("RGB", img.size, (255, 255, 255))
            if img.mode == "P":
                img = img.convert("RGBA")
            if img.mode == "RGBA":
                background.paste(img, mask=img.split()[-1])
            return background
        return img

    def resize_image(
        self,
        input_path: Path,
        output_path: Path,
        config: ProcessingConfig,
    ) -> bool:
        """Resize a single image.

        Args:
            input_path: Path to input image
            output_path: Path to save resized image
            config: Processing configuration

        Returns:
            True if successful, False otherwise

        Raises:
            ImageProcessingError: On processing failures
        """
        log = logger.bind(input=str(input_path), output=str(output_path))

        try:
            log.debug("Starting image resize")

            with Image.open(input_path) as img:
                # Store original info
                original_size = img.size
                original_format = img.format

                # Convert color mode if needed
                img = self.convert_rgba_to_rgb(img, config.output_format)

                # Calculate new dimensions
                new_size = self.calculate_new_dimensions(img.size, config)
                log.debug(
                    "Calculated dimensions",
                    original=original_size,
                    new=new_size,
                )

                # Resize image using configured filter
                resampling = self.RESAMPLING_FILTERS[config.resampling_filter]
                resized = img.resize(new_size, resampling)

                # Prepare save parameters
                save_kwargs = {"format": config.output_format.value}

                if config.output_format in (ImageFormat.JPEG, ImageFormat.WEBP):
                    save_kwargs["quality"] = config.quality
                    save_kwargs["optimize"] = config.optimize

                if config.output_format == ImageFormat.PNG:
                    save_kwargs["optimize"] = config.optimize

                # Preserve EXIF metadata if requested
                if config.preserve_metadata and hasattr(img, "info"):
                    exif = img.info.get("exif")
                    if exif:
                        save_kwargs["exif"] = exif

                # Create output directory if needed
                output_path.parent.mkdir(parents=True, exist_ok=True)

                # Save resized image
                resized.save(output_path, **save_kwargs)

                log.info(
                    "Image resized successfully",
                    original_size=original_size,
                    new_size=new_size,
                    original_format=original_format,
                    output_format=config.output_format.value,
                )
                return True

        except FileNotFoundError as e:
            log.error("Input file not found", error=str(e))
            raise ImageProcessingError(f"Input file not found: {input_path}") from e
        except PermissionError as e:
            log.error("Permission denied", error=str(e))
            raise ImageProcessingError(f"Permission denied: {e}") from e
        except Exception as e:
            log.error("Image processing failed", error=str(e))
            raise ImageProcessingError(f"Failed to process {input_path}: {e}") from e

    def batch_resize(
        self,
        input_folder: Path,
        output_folder: Path,
        config: ProcessingConfig,
        progress_callback: Optional[Callable[[int, int, str], None]] = None,
    ) -> ProcessingResult:
        """Resize all images in a folder.

        Args:
            input_folder: Path to folder containing images
            output_folder: Path to save resized images
            config: Processing configuration
            progress_callback: Optional callback(current, total, filename)

        Returns:
            ProcessingResult with statistics

        Raises:
            ImageProcessingError: On critical failures
        """
        log = logger.bind(input_folder=str(input_folder), output_folder=str(output_folder))
        log.info("Starting batch resize operation")

        # Validate input folder
        if not input_folder.exists():
            raise ImageProcessingError(f"Input folder does not exist: {input_folder}")

        if not input_folder.is_dir():
            raise ImageProcessingError(f"Input path is not a directory: {input_folder}")

        # Find all supported images
        image_files: List[Path] = []
        for root, _, files in os.walk(input_folder):
            root_path = Path(root)
            for file in files:
                file_path = root_path / file
                if self.is_supported_image(file_path):
                    image_files.append(file_path)

        total = len(image_files)
        log.info(f"Found {total} images to process")

        if total == 0:
            log.warning("No supported images found in input folder")
            return ProcessingResult(total=0, successful=0, failed=0, errors=[])

        # Determine output extension
        format_extensions = {
            ImageFormat.JPEG: ".jpg",
            ImageFormat.PNG: ".png",
            ImageFormat.WEBP: ".webp",
            ImageFormat.BMP: ".bmp",
            ImageFormat.TIFF: ".tiff",
            ImageFormat.GIF: ".gif",
        }
        output_ext = format_extensions[config.output_format]

        # Process each image
        success_count = 0
        errors: List[str] = []

        for idx, input_path in enumerate(image_files, 1):
            # Calculate relative path to maintain folder structure
            try:
                rel_path = input_path.relative_to(input_folder)
            except ValueError:
                rel_path = Path(input_path.name)

            output_filename = rel_path.with_suffix(output_ext)
            output_path = output_folder / output_filename

            # Call progress callback
            if progress_callback:
                progress_callback(idx, total, input_path.name)

            # Resize image
            try:
                if self.resize_image(input_path, output_path, config):
                    success_count += 1
            except ImageProcessingError as e:
                error_msg = f"{input_path.name}: {str(e)}"
                errors.append(error_msg)
                log.warning("Failed to process image", file=str(input_path), error=str(e))

        result = ProcessingResult(
            total=total,
            successful=success_count,
            failed=total - success_count,
            errors=errors,
        )

        log.info(
            "Batch resize completed",
            total=result.total,
            successful=result.successful,
            failed=result.failed,
            success_rate=f"{result.success_rate:.1f}%",
        )

        return result

    def get_image_info(self, image_path: Path) -> Optional[dict]:
        """Get information about an image.

        Args:
            image_path: Path to image file

        Returns:
            Dictionary with image information or None on error
        """
        try:
            with Image.open(image_path) as img:
                return {
                    "size": img.size,
                    "width": img.size[0],
                    "height": img.size[1],
                    "format": img.format,
                    "mode": img.mode,
                    "file_size": image_path.stat().st_size,
                    "file_size_mb": image_path.stat().st_size / (1024 * 1024),
                }
        except Exception as e:
            logger.error("Failed to get image info", path=str(image_path), error=str(e))
            return None
