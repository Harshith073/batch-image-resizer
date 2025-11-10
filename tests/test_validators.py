"""Tests for validation utilities."""

from pathlib import Path

import pytest

from batch_image_resizer.core.exceptions import InvalidConfigurationError
from batch_image_resizer.utils.validators import (
    sanitize_filename,
    validate_directory,
    validate_file,
    validate_image_dimensions,
)


class TestValidateDirectory:
    """Test suite for directory validation."""

    def test_validate_existing_directory(self, temp_dir: Path) -> None:
        """Test validating an existing directory."""
        validated = validate_directory(temp_dir, must_exist=True)
        assert validated == temp_dir.resolve()

    def test_validate_nonexistent_directory_allowed(self, temp_dir: Path) -> None:
        """Test validating a nonexistent directory when allowed."""
        nonexistent = temp_dir / "does_not_exist"
        validated = validate_directory(nonexistent, must_exist=False)
        assert validated == nonexistent.resolve()

    def test_validate_nonexistent_directory_required(self, temp_dir: Path) -> None:
        """Test validation fails for nonexistent directory when required."""
        nonexistent = temp_dir / "does_not_exist"
        with pytest.raises(InvalidConfigurationError, match="does not exist"):
            validate_directory(nonexistent, must_exist=True)

    def test_validate_file_as_directory(self, sample_image: Path) -> None:
        """Test validation fails when path is a file, not directory."""
        with pytest.raises(InvalidConfigurationError, match="not a directory"):
            validate_directory(sample_image, must_exist=True)

    def test_validate_writable_directory(self, temp_dir: Path) -> None:
        """Test validating writable directory."""
        validated = validate_directory(temp_dir, must_be_writable=True)
        assert validated == temp_dir.resolve()


class TestValidateFile:
    """Test suite for file validation."""

    def test_validate_existing_file(self, sample_image: Path) -> None:
        """Test validating an existing file."""
        validated = validate_file(sample_image, must_exist=True)
        assert validated == sample_image.resolve()

    def test_validate_nonexistent_file_allowed(self, temp_dir: Path) -> None:
        """Test validating a nonexistent file when allowed."""
        nonexistent = temp_dir / "does_not_exist.txt"
        validated = validate_file(nonexistent, must_exist=False)
        assert validated == nonexistent.resolve()

    def test_validate_nonexistent_file_required(self, temp_dir: Path) -> None:
        """Test validation fails for nonexistent file when required."""
        nonexistent = temp_dir / "does_not_exist.txt"
        with pytest.raises(InvalidConfigurationError, match="does not exist"):
            validate_file(nonexistent, must_exist=True)

    def test_validate_directory_as_file(self, temp_dir: Path) -> None:
        """Test validation fails when path is a directory, not file."""
        with pytest.raises(InvalidConfigurationError, match="not a file"):
            validate_file(temp_dir, must_exist=True)

    def test_validate_allowed_extensions(self, sample_image: Path) -> None:
        """Test file validation with allowed extensions."""
        validated = validate_file(sample_image, allowed_extensions=[".jpg", ".jpeg", ".png"])
        assert validated == sample_image.resolve()

    def test_validate_disallowed_extension(self, temp_dir: Path) -> None:
        """Test validation fails for disallowed extension."""
        text_file = temp_dir / "test.txt"
        text_file.write_text("test")

        with pytest.raises(InvalidConfigurationError, match="not allowed"):
            validate_file(text_file, allowed_extensions=[".jpg", ".png"])


class TestValidateImageDimensions:
    """Test suite for image dimension validation."""

    def test_validate_valid_dimensions(self) -> None:
        """Test validating valid dimensions."""
        width, height = validate_image_dimensions(800, 600)
        assert width == 800
        assert height == 600

    def test_validate_width_only(self) -> None:
        """Test validating width only."""
        width, height = validate_image_dimensions(800, None)
        assert width == 800
        assert height is None

    def test_validate_height_only(self) -> None:
        """Test validating height only."""
        width, height = validate_image_dimensions(None, 600)
        assert width is None
        assert height == 600

    def test_validate_no_dimensions(self) -> None:
        """Test validation fails without any dimensions."""
        with pytest.raises(InvalidConfigurationError, match="Must specify at least"):
            validate_image_dimensions(None, None)

    def test_validate_zero_width(self) -> None:
        """Test validation fails for zero width."""
        with pytest.raises(InvalidConfigurationError, match="must be positive"):
            validate_image_dimensions(0, 600)

    def test_validate_negative_width(self) -> None:
        """Test validation fails for negative width."""
        with pytest.raises(InvalidConfigurationError, match="must be positive"):
            validate_image_dimensions(-100, 600)

    def test_validate_width_exceeds_maximum(self) -> None:
        """Test validation fails when width exceeds maximum."""
        with pytest.raises(InvalidConfigurationError, match="exceeds maximum"):
            validate_image_dimensions(70000, None)

    def test_validate_height_exceeds_maximum(self) -> None:
        """Test validation fails when height exceeds maximum."""
        with pytest.raises(InvalidConfigurationError, match="exceeds maximum"):
            validate_image_dimensions(None, 70000)


class TestSanitizeFilename:
    """Test suite for filename sanitization."""

    def test_sanitize_normal_filename(self) -> None:
        """Test sanitizing a normal filename."""
        result = sanitize_filename("image.jpg")
        assert result == "image.jpg"

    def test_sanitize_path_separators(self) -> None:
        """Test removing path separators."""
        result = sanitize_filename("folder/image.jpg")
        assert "/" not in result
        assert result == "folder_image.jpg"

    def test_sanitize_dangerous_characters(self) -> None:
        """Test removing dangerous characters."""
        result = sanitize_filename('image<>:"|?*.jpg')
        assert all(c not in result for c in '<>:"|?*')

    def test_sanitize_long_filename(self) -> None:
        """Test truncating long filenames."""
        long_name = "a" * 300 + ".jpg"
        result = sanitize_filename(long_name, max_length=255)
        assert len(result) <= 255
        assert result.endswith(".jpg")

    def test_sanitize_null_bytes(self) -> None:
        """Test removing null bytes."""
        result = sanitize_filename("image\0test.jpg")
        assert "\0" not in result
