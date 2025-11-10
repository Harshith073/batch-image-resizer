"""
Batch Image Resizer - Professional-grade image processing tool.

A powerful, fast, and user-friendly application for batch resizing images
with support for multiple formats, quality settings, and both CLI and GUI interfaces.
"""

__version__ = "2.0.0"
__author__ = "Batch Image Resizer Contributors"
__license__ = "MIT"

from batch_image_resizer.core.processor import ImageProcessor, ProcessingResult

__all__ = ["ImageProcessor", "ProcessingResult", "__version__"]
