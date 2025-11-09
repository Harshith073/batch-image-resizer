#!/usr/bin/env python3
"""
Simple test to verify modules load correctly.
Run this to check if dependencies are installed.
"""

import sys


def test_imports():
    """Test that all required modules can be imported."""
    print("Testing module imports...")
    print("-" * 50)

    # Test PIL/Pillow
    try:
        from PIL import Image
        print("✓ Pillow (PIL) - OK")
    except ImportError as e:
        print("✗ Pillow (PIL) - FAILED")
        print(f"  Error: {e}")
        print("  Install with: pip install Pillow")
        return False

    # Test tkinter
    try:
        import tkinter as tk
        print("✓ tkinter - OK")
    except ImportError as e:
        print("✗ tkinter - FAILED")
        print(f"  Error: {e}")
        print("  tkinter should come with Python. Try reinstalling Python.")
        return False

    # Test image_processor module
    try:
        from image_processor import ImageProcessor
        print("✓ image_processor module - OK")

        # Test a simple method
        exts = ImageProcessor.get_supported_extensions()
        print(f"  Supported formats: {', '.join(exts)}")
    except Exception as e:
        print("✗ image_processor module - FAILED")
        print(f"  Error: {e}")
        return False

    # Test batch_resizer_gui module
    try:
        # Just try to import, don't instantiate (requires display)
        import batch_resizer_gui
        print("✓ batch_resizer_gui module - OK")
    except Exception as e:
        print("✗ batch_resizer_gui module - FAILED")
        print(f"  Error: {e}")
        return False

    # Test batch_resizer_cli module
    try:
        import batch_resizer_cli
        print("✓ batch_resizer_cli module - OK")
    except Exception as e:
        print("✗ batch_resizer_cli module - FAILED")
        print(f"  Error: {e}")
        return False

    print("-" * 50)
    print("✓ All modules loaded successfully!")
    print()
    print("You can now run:")
    print("  python batch_resizer_gui.py  # For GUI version")
    print("  python batch_resizer_cli.py --help  # For CLI version")
    return True


def main():
    """Main entry point."""
    print("Batch Image Resizer - Module Test")
    print("=" * 50)
    print()

    success = test_imports()

    print()
    if success:
        print("✓ All tests passed! The application is ready to use.")
        return 0
    else:
        print("✗ Some tests failed. Please fix the issues above.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
