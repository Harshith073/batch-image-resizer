"""
Image processing module for batch resizing images.
Handles image resizing while maintaining aspect ratio, format conversion, and quality settings.
"""

import os
from PIL import Image
from typing import Tuple, List, Optional, Callable
from pathlib import Path


class ImageProcessor:
    """Handles batch image processing operations."""

    # Supported image formats
    SUPPORTED_FORMATS = {
        'JPEG': ['.jpg', '.jpeg'],
        'PNG': ['.png'],
        'WEBP': ['.webp'],
        'BMP': ['.bmp'],
        'TIFF': ['.tiff', '.tif'],
        'GIF': ['.gif']
    }

    @staticmethod
    def get_supported_extensions() -> List[str]:
        """Get list of all supported file extensions."""
        extensions = []
        for exts in ImageProcessor.SUPPORTED_FORMATS.values():
            extensions.extend(exts)
        return extensions

    @staticmethod
    def is_supported_image(file_path: str) -> bool:
        """Check if a file is a supported image format."""
        ext = os.path.splitext(file_path)[1].lower()
        return ext in ImageProcessor.get_supported_extensions()

    @staticmethod
    def calculate_new_dimensions(
        original_size: Tuple[int, int],
        target_width: Optional[int] = None,
        target_height: Optional[int] = None,
        maintain_aspect: bool = True
    ) -> Tuple[int, int]:
        """
        Calculate new dimensions while maintaining aspect ratio.

        Args:
            original_size: (width, height) of original image
            target_width: Desired width (None to auto-calculate)
            target_height: Desired height (None to auto-calculate)
            maintain_aspect: Whether to maintain aspect ratio

        Returns:
            Tuple of (new_width, new_height)
        """
        orig_width, orig_height = original_size

        if not maintain_aspect:
            return (target_width or orig_width, target_height or orig_height)

        # If both dimensions provided, fit within bounds
        if target_width and target_height:
            ratio = min(target_width / orig_width, target_height / orig_height)
            return (int(orig_width * ratio), int(orig_height * ratio))

        # If only width provided
        if target_width:
            ratio = target_width / orig_width
            return (target_width, int(orig_height * ratio))

        # If only height provided
        if target_height:
            ratio = target_height / orig_height
            return (int(orig_width * ratio), target_height)

        # If neither provided, return original
        return original_size

    @staticmethod
    def resize_image(
        input_path: str,
        output_path: str,
        width: Optional[int] = None,
        height: Optional[int] = None,
        quality: int = 95,
        output_format: Optional[str] = None,
        maintain_aspect: bool = True
    ) -> bool:
        """
        Resize a single image.

        Args:
            input_path: Path to input image
            output_path: Path to save resized image
            width: Target width (None to auto-calculate)
            height: Target height (None to auto-calculate)
            quality: JPEG quality (1-100)
            output_format: Output format (JPEG, PNG, etc.)
            maintain_aspect: Whether to maintain aspect ratio

        Returns:
            True if successful, False otherwise
        """
        try:
            with Image.open(input_path) as img:
                # Convert RGBA to RGB if saving as JPEG
                if output_format == 'JPEG' and img.mode in ('RGBA', 'LA', 'P'):
                    # Create white background
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                    img = background

                # Calculate new dimensions
                new_size = ImageProcessor.calculate_new_dimensions(
                    img.size, width, height, maintain_aspect
                )

                # Resize image using high-quality resampling
                resized = img.resize(new_size, Image.Resampling.LANCZOS)

                # Prepare save parameters
                save_kwargs = {}
                if output_format == 'JPEG':
                    save_kwargs['quality'] = quality
                    save_kwargs['optimize'] = True
                elif output_format == 'PNG':
                    save_kwargs['optimize'] = True
                elif output_format == 'WEBP':
                    save_kwargs['quality'] = quality

                # Create output directory if it doesn't exist
                os.makedirs(os.path.dirname(output_path), exist_ok=True)

                # Save resized image
                resized.save(output_path, format=output_format, **save_kwargs)

                return True

        except Exception as e:
            print(f"Error processing {input_path}: {str(e)}")
            return False

    @staticmethod
    def batch_resize(
        input_folder: str,
        output_folder: str,
        width: Optional[int] = None,
        height: Optional[int] = None,
        quality: int = 95,
        output_format: str = 'JPEG',
        maintain_aspect: bool = True,
        progress_callback: Optional[Callable[[int, int, str], None]] = None
    ) -> Tuple[int, int]:
        """
        Resize all images in a folder.

        Args:
            input_folder: Path to folder containing images
            output_folder: Path to save resized images
            width: Target width
            height: Target height
            quality: JPEG quality (1-100)
            output_format: Output format
            maintain_aspect: Whether to maintain aspect ratio
            progress_callback: Optional callback(current, total, filename)

        Returns:
            Tuple of (successful_count, total_count)
        """
        # Get all supported images in folder
        image_files = []
        for root, _, files in os.walk(input_folder):
            for file in files:
                file_path = os.path.join(root, file)
                if ImageProcessor.is_supported_image(file_path):
                    image_files.append(file_path)

        total = len(image_files)
        success_count = 0

        # Determine output extension
        format_extensions = {
            'JPEG': '.jpg',
            'PNG': '.png',
            'WEBP': '.webp',
            'BMP': '.bmp',
            'TIFF': '.tiff',
            'GIF': '.gif'
        }
        output_ext = format_extensions.get(output_format, '.jpg')

        # Process each image
        for idx, input_path in enumerate(image_files, 1):
            # Calculate relative path to maintain folder structure
            rel_path = os.path.relpath(input_path, input_folder)
            output_filename = os.path.splitext(rel_path)[0] + output_ext
            output_path = os.path.join(output_folder, output_filename)

            # Call progress callback
            if progress_callback:
                progress_callback(idx, total, os.path.basename(input_path))

            # Resize image
            if ImageProcessor.resize_image(
                input_path, output_path, width, height,
                quality, output_format, maintain_aspect
            ):
                success_count += 1

        return success_count, total

    @staticmethod
    def get_image_info(image_path: str) -> Optional[dict]:
        """
        Get information about an image.

        Returns:
            Dictionary with image info or None if error
        """
        try:
            with Image.open(image_path) as img:
                return {
                    'size': img.size,
                    'width': img.size[0],
                    'height': img.size[1],
                    'format': img.format,
                    'mode': img.mode,
                    'file_size': os.path.getsize(image_path)
                }
        except Exception as e:
            print(f"Error getting info for {image_path}: {str(e)}")
            return None
