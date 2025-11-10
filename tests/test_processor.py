"""Tests for the image processor module."""

from pathlib import Path

import pytest
from PIL import Image

from batch_image_resizer.core.config import ImageFormat, ProcessingConfig, ResizeMode
from batch_image_resizer.core.exceptions import ImageProcessingError
from batch_image_resizer.core.processor import ImageProcessor


class TestImageProcessor:
    """Test suite for ImageProcessor class."""

    def test_get_supported_extensions(self) -> None:
        """Test getting list of supported extensions."""
        extensions = ImageProcessor.get_supported_extensions()
        assert isinstance(extensions, list)
        assert ".jpg" in extensions
        assert ".png" in extensions
        assert ".webp" in extensions
        assert len(extensions) > 0

    def test_is_supported_image_true(self, sample_image: Path) -> None:
        """Test checking if a file is a supported image format."""
        assert ImageProcessor.is_supported_image(sample_image) is True

    def test_is_supported_image_false(self, temp_dir: Path) -> None:
        """Test checking unsupported file format."""
        text_file = temp_dir / "test.txt"
        text_file.write_text("not an image")
        assert ImageProcessor.is_supported_image(text_file) is False

    def test_calculate_new_dimensions_fit_mode(self) -> None:
        """Test dimension calculation in FIT mode."""
        config = ProcessingConfig(width=400, height=None)
        new_dims = ImageProcessor.calculate_new_dimensions((800, 600), config)
        assert new_dims == (400, 300)  # Maintains aspect ratio

    def test_calculate_new_dimensions_exact_mode(self) -> None:
        """Test dimension calculation in EXACT mode."""
        config = ProcessingConfig(width=400, height=200, resize_mode=ResizeMode.EXACT)
        new_dims = ImageProcessor.calculate_new_dimensions((800, 600), config)
        assert new_dims == (400, 200)  # Ignores aspect ratio

    def test_calculate_new_dimensions_both_dimensions(self) -> None:
        """Test dimension calculation with both width and height."""
        config = ProcessingConfig(width=400, height=400)
        new_dims = ImageProcessor.calculate_new_dimensions((800, 600), config)
        # Should fit within 400x400 maintaining aspect ratio
        assert new_dims[0] <= 400
        assert new_dims[1] <= 400

    def test_resize_image_success(
        self, sample_image: Path, output_dir: Path, basic_config: ProcessingConfig
    ) -> None:
        """Test successful image resizing."""
        processor = ImageProcessor()
        output_path = output_dir / "resized.jpg"

        result = processor.resize_image(sample_image, output_path, basic_config)

        assert result is True
        assert output_path.exists()

        # Verify dimensions
        with Image.open(output_path) as img:
            assert img.size[0] == 400  # Width should be 400
            assert img.size[1] == 300  # Height maintains aspect ratio

    def test_resize_image_format_conversion(
        self, sample_image: Path, output_dir: Path
    ) -> None:
        """Test image format conversion during resize."""
        processor = ImageProcessor()
        config = ProcessingConfig(width=300, output_format=ImageFormat.PNG)
        output_path = output_dir / "resized.png"

        processor.resize_image(sample_image, output_path, config)

        assert output_path.exists()
        with Image.open(output_path) as img:
            assert img.format == "PNG"

    def test_resize_image_rgba_to_rgb_conversion(self, temp_dir: Path, output_dir: Path) -> None:
        """Test RGBA to RGB conversion for JPEG output."""
        # Create RGBA image
        rgba_image = temp_dir / "rgba.png"
        img = Image.new("RGBA", (400, 300), (255, 0, 0, 128))
        img.save(rgba_image, "PNG")

        processor = ImageProcessor()
        config = ProcessingConfig(width=200, output_format=ImageFormat.JPEG)
        output_path = output_dir / "converted.jpg"

        processor.resize_image(rgba_image, output_path, config)

        assert output_path.exists()
        with Image.open(output_path) as result_img:
            assert result_img.mode == "RGB"

    def test_resize_image_nonexistent_file(self, output_dir: Path, basic_config: ProcessingConfig) -> None:
        """Test resizing a nonexistent image file."""
        processor = ImageProcessor()
        nonexistent = Path("/nonexistent/image.jpg")
        output_path = output_dir / "output.jpg"

        with pytest.raises(ImageProcessingError):
            processor.resize_image(nonexistent, output_path, basic_config)

    def test_batch_resize_success(
        self, sample_images: Path, output_dir: Path, basic_config: ProcessingConfig
    ) -> None:
        """Test successful batch resizing."""
        processor = ImageProcessor()

        result = processor.batch_resize(sample_images, output_dir, basic_config)

        assert result.total == 5  # 4 images in root + 1 in subdir
        assert result.successful == 5
        assert result.failed == 0
        assert result.success_rate == 100.0

        # Verify output files exist
        assert (output_dir / "test1.jpg").exists()
        assert (output_dir / "test2.jpg").exists()  # PNG converted to JPG
        assert (output_dir / "subdir" / "test5.jpg").exists()

    def test_batch_resize_with_progress_callback(
        self, sample_images: Path, output_dir: Path, basic_config: ProcessingConfig
    ) -> None:
        """Test batch resize with progress callback."""
        processor = ImageProcessor()
        progress_calls = []

        def progress_callback(current: int, total: int, filename: str) -> None:
            progress_calls.append((current, total, filename))

        result = processor.batch_resize(
            sample_images, output_dir, basic_config, progress_callback
        )

        assert result.successful == 5
        assert len(progress_calls) == 5
        assert progress_calls[0][0] == 1  # First call
        assert progress_calls[-1][0] == 5  # Last call
        assert all(call[1] == 5 for call in progress_calls)  # Total is always 5

    def test_batch_resize_nonexistent_folder(
        self, output_dir: Path, basic_config: ProcessingConfig
    ) -> None:
        """Test batch resize with nonexistent input folder."""
        processor = ImageProcessor()
        nonexistent = Path("/nonexistent/folder")

        with pytest.raises(ImageProcessingError, match="does not exist"):
            processor.batch_resize(nonexistent, output_dir, basic_config)

    def test_batch_resize_empty_folder(
        self, temp_dir: Path, output_dir: Path, basic_config: ProcessingConfig
    ) -> None:
        """Test batch resize with empty input folder."""
        empty_dir = temp_dir / "empty"
        empty_dir.mkdir()

        processor = ImageProcessor()
        result = processor.batch_resize(empty_dir, output_dir, basic_config)

        assert result.total == 0
        assert result.successful == 0
        assert result.failed == 0

    def test_get_image_info_success(self, sample_image: Path) -> None:
        """Test getting image information."""
        processor = ImageProcessor()
        info = processor.get_image_info(sample_image)

        assert info is not None
        assert info["width"] == 800
        assert info["height"] == 600
        assert info["format"] == "JPEG"
        assert info["file_size"] > 0
        assert "file_size_mb" in info

    def test_get_image_info_nonexistent(self) -> None:
        """Test getting info for nonexistent image."""
        processor = ImageProcessor()
        info = processor.get_image_info(Path("/nonexistent/image.jpg"))

        assert info is None

    def test_convert_rgba_to_rgb_jpeg(self) -> None:
        """Test RGBA to RGB conversion for JPEG format."""
        img = Image.new("RGBA", (100, 100), (255, 0, 0, 128))
        converted = ImageProcessor.convert_rgba_to_rgb(img, ImageFormat.JPEG)

        assert converted.mode == "RGB"

    def test_convert_rgba_to_rgb_png(self) -> None:
        """Test RGBA image stays RGBA for PNG format."""
        img = Image.new("RGBA", (100, 100), (255, 0, 0, 128))
        converted = ImageProcessor.convert_rgba_to_rgb(img, ImageFormat.PNG)

        assert converted.mode == "RGBA"  # No conversion needed for PNG

    def test_processing_result_success_rate(self) -> None:
        """Test ProcessingResult success rate calculation."""
        from batch_image_resizer.core.processor import ProcessingResult

        result = ProcessingResult(total=10, successful=8, failed=2, errors=[])
        assert result.success_rate == 80.0

        result_zero = ProcessingResult(total=0, successful=0, failed=0, errors=[])
        assert result_zero.success_rate == 0.0
