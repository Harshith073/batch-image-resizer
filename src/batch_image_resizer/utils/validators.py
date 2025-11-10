"""Input validation utilities with security best practices."""

import re
from pathlib import Path
from typing import Optional, Tuple

from batch_image_resizer.core.exceptions import InvalidConfigurationError


# Security: Prevent path traversal attacks
DANGEROUS_PATH_PATTERNS = [
    r"\.\.",  # Parent directory
    r"~",  # Home directory expansion
    r"\$",  # Shell variable expansion
]


def validate_path_security(path: Path) -> None:
    """Validate that a path doesn't contain dangerous patterns.

    Args:
        path: Path to validate

    Raises:
        InvalidConfigurationError: If path contains dangerous patterns
    """
    path_str = str(path)

    for pattern in DANGEROUS_PATH_PATTERNS:
        if re.search(pattern, path_str):
            raise InvalidConfigurationError(
                f"Path contains potentially dangerous pattern: {pattern}"
            )


def validate_directory(
    path: Path,
    must_exist: bool = True,
    must_be_writable: bool = False,
) -> Path:
    """Validate a directory path.

    Args:
        path: Path to validate
        must_exist: Whether directory must exist
        must_be_writable: Whether directory must be writable

    Returns:
        Validated Path object

    Raises:
        InvalidConfigurationError: If validation fails
    """
    # Security validation
    validate_path_security(path)

    # Resolve to absolute path
    path = path.resolve()

    if must_exist:
        if not path.exists():
            raise InvalidConfigurationError(f"Directory does not exist: {path}")

        if not path.is_dir():
            raise InvalidConfigurationError(f"Path is not a directory: {path}")

    if must_be_writable:
        # Try to create a test file to check write permissions
        test_file = path / ".write_test"
        try:
            test_file.touch()
            test_file.unlink()
        except PermissionError as e:
            raise InvalidConfigurationError(f"Directory is not writable: {path}") from e
        except Exception as e:
            raise InvalidConfigurationError(f"Cannot write to directory: {path}") from e

    return path


def validate_file(
    path: Path,
    must_exist: bool = True,
    allowed_extensions: Optional[list] = None,
) -> Path:
    """Validate a file path.

    Args:
        path: Path to validate
        must_exist: Whether file must exist
        allowed_extensions: List of allowed extensions (e.g., ['.jpg', '.png'])

    Returns:
        Validated Path object

    Raises:
        InvalidConfigurationError: If validation fails
    """
    # Security validation
    validate_path_security(path)

    # Resolve to absolute path
    path = path.resolve()

    if must_exist:
        if not path.exists():
            raise InvalidConfigurationError(f"File does not exist: {path}")

        if not path.is_file():
            raise InvalidConfigurationError(f"Path is not a file: {path}")

    if allowed_extensions:
        ext = path.suffix.lower()
        if ext not in allowed_extensions:
            raise InvalidConfigurationError(
                f"File extension '{ext}' not allowed. Allowed: {allowed_extensions}"
            )

    return path


def validate_image_dimensions(
    width: Optional[int],
    height: Optional[int],
    max_dimension: int = 65535,
) -> Tuple[Optional[int], Optional[int]]:
    """Validate image dimensions.

    Args:
        width: Width in pixels
        height: Height in pixels
        max_dimension: Maximum allowed dimension

    Returns:
        Tuple of validated (width, height)

    Raises:
        InvalidConfigurationError: If dimensions are invalid
    """
    if width is not None:
        if width < 1:
            raise InvalidConfigurationError(f"Width must be positive, got: {width}")
        if width > max_dimension:
            raise InvalidConfigurationError(
                f"Width exceeds maximum ({max_dimension}): {width}"
            )

    if height is not None:
        if height < 1:
            raise InvalidConfigurationError(f"Height must be positive, got: {height}")
        if height > max_dimension:
            raise InvalidConfigurationError(
                f"Height exceeds maximum ({max_dimension}): {height}"
            )

    if width is None and height is None:
        raise InvalidConfigurationError("Must specify at least width or height")

    return width, height


def sanitize_filename(filename: str, max_length: int = 255) -> str:
    """Sanitize a filename to prevent security issues.

    Args:
        filename: Original filename
        max_length: Maximum filename length

    Returns:
        Sanitized filename
    """
    # Remove path separators and null bytes
    sanitized = filename.replace("/", "_").replace("\\", "_").replace("\0", "")

    # Remove other dangerous characters
    sanitized = re.sub(r'[<>:"|?*]', "_", sanitized)

    # Limit length
    if len(sanitized) > max_length:
        name, ext = sanitized.rsplit(".", 1) if "." in sanitized else (sanitized, "")
        max_name_length = max_length - len(ext) - 1
        sanitized = f"{name[:max_name_length]}.{ext}" if ext else name[:max_length]

    return sanitized
