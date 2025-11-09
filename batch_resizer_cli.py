#!/usr/bin/env python3
"""
Batch Image Resizer - Command Line Interface
Simple CLI for batch resizing images without GUI.
"""

import argparse
import sys
from pathlib import Path
from image_processor import ImageProcessor


def progress_callback(current, total, filename):
    """Display progress in terminal."""
    percentage = (current / total) * 100
    bar_length = 40
    filled = int(bar_length * current / total)
    bar = '=' * filled + '-' * (bar_length - filled)
    print(f'\r[{bar}] {percentage:.1f}% ({current}/{total}) - {filename[:30]}', end='', flush=True)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Batch resize images in a folder',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Resize all images to width 800px
  python batch_resizer_cli.py input/ output/ -w 800

  # Resize to 1920x1080, maintain aspect ratio
  python batch_resizer_cli.py input/ output/ -w 1920 -h 1080

  # Convert to PNG with custom dimensions
  python batch_resizer_cli.py input/ output/ -w 500 -f PNG

  # High quality JPEG at 1200px width
  python batch_resizer_cli.py input/ output/ -w 1200 -q 95 -f JPEG
        """
    )

    parser.add_argument(
        'input_folder',
        help='Input folder containing images'
    )
    parser.add_argument(
        'output_folder',
        help='Output folder for resized images'
    )
    parser.add_argument(
        '-w', '--width',
        type=int,
        help='Target width in pixels'
    )
    parser.add_argument(
        '-h', '--height',
        type=int,
        dest='height',
        help='Target height in pixels'
    )
    parser.add_argument(
        '-q', '--quality',
        type=int,
        default=95,
        choices=range(1, 101),
        metavar='[1-100]',
        help='JPEG/WEBP quality (1-100, default: 95)'
    )
    parser.add_argument(
        '-f', '--format',
        default='JPEG',
        choices=['JPEG', 'PNG', 'WEBP', 'BMP', 'TIFF', 'GIF'],
        help='Output format (default: JPEG)'
    )
    parser.add_argument(
        '--no-aspect',
        action='store_true',
        help='Don\'t maintain aspect ratio'
    )
    parser.add_argument(
        '--quiet',
        action='store_true',
        help='Don\'t show progress'
    )

    args = parser.parse_args()

    # Validate input
    input_path = Path(args.input_folder)
    if not input_path.exists():
        print(f"Error: Input folder '{args.input_folder}' does not exist.", file=sys.stderr)
        return 1

    if not input_path.is_dir():
        print(f"Error: '{args.input_folder}' is not a directory.", file=sys.stderr)
        return 1

    if not args.width and not args.height:
        print("Error: Must specify at least width (-w) or height (-h).", file=sys.stderr)
        return 1

    # Show configuration
    if not args.quiet:
        print("Batch Image Resizer")
        print("=" * 50)
        print(f"Input:  {args.input_folder}")
        print(f"Output: {args.output_folder}")
        print(f"Size:   {args.width or 'auto'}x{args.height or 'auto'}")
        print(f"Format: {args.format}")
        print(f"Quality: {args.quality}")
        print(f"Aspect: {'maintained' if not args.no_aspect else 'ignored'}")
        print("=" * 50)
        print()

    # Perform batch resize
    try:
        callback = None if args.quiet else progress_callback

        success, total = ImageProcessor.batch_resize(
            args.input_folder,
            args.output_folder,
            width=args.width,
            height=args.height,
            quality=args.quality,
            output_format=args.format,
            maintain_aspect=not args.no_aspect,
            progress_callback=callback
        )

        if not args.quiet:
            print()  # New line after progress bar
            print()
            print(f"✓ Successfully resized {success} out of {total} images")
            print(f"✓ Output saved to: {args.output_folder}")

        return 0 if success == total else 1

    except KeyboardInterrupt:
        print("\n\nInterrupted by user.", file=sys.stderr)
        return 130
    except Exception as e:
        print(f"\nError: {str(e)}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
