"""Custom exceptions for the batch image resizer."""


class ImageProcessingError(Exception):
    """Base exception for all image processing errors."""

    pass


class InvalidConfigurationError(ImageProcessingError):
    """Raised when configuration is invalid."""

    pass


class UnsupportedFormatError(ImageProcessingError):
    """Raised when an unsupported image format is encountered."""

    pass


class FileNotFoundError(ImageProcessingError):
    """Raised when an input file cannot be found."""

    pass


class PermissionError(ImageProcessingError):
    """Raised when file permissions prevent operation."""

    pass
