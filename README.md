# Batch Image Resizer

A powerful, fast, and user-friendly desktop application for batch resizing entire folders of images. Built with Python, Pillow, and tkinter, this tool makes it easy to resize, convert, and optimize large photo collections for web uploads, printing, or storage optimization.

## Features

- **Batch Processing**: Resize entire folders of images in one go
- **Custom Dimensions**: Set custom width and/or height for resized images
- **Aspect Ratio Control**: Maintain or ignore aspect ratio as needed
- **Multiple Formats**: Support for JPEG, PNG, WEBP, BMP, TIFF, and GIF
- **Quality Control**: Adjustable quality settings (1-100) for compressed formats
- **Preview Functionality**: Preview how images will look before batch processing
- **Progress Tracking**: Real-time progress bar and status updates
- **Folder Structure**: Maintains original folder structure in output
- **High-Quality Resampling**: Uses Lanczos resampling for best quality
- **Local Processing**: All processing happens locally - no internet required
- **Efficient**: Optimized for handling large photo collections

## Screenshots

The application features:
- Clean, intuitive GUI with folder browsing
- Real-time preview of resize settings
- Progress bar with file-by-file status updates
- Quality slider for fine-tuned control
- Format selection dropdown

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone or download this repository:
```bash
git clone <repository-url>
cd batch-image-resizer
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

That's it! You're ready to use the application.

## Usage

### Starting the Application

Run the application with:
```bash
python batch_resizer_gui.py
```

### Step-by-Step Guide

1. **Select Input Folder**
   - Click "Browse..." next to "Input Folder"
   - Choose the folder containing images you want to resize
   - The app will automatically suggest an output folder

2. **Select Output Folder**
   - Click "Browse..." next to "Output Folder"
   - Choose where to save resized images
   - Can be the same as input folder (will create subdirectory)

3. **Configure Resize Settings**
   - **Width**: Enter desired width in pixels (optional)
   - **Height**: Enter desired height in pixels (optional)
   - **Maintain Aspect Ratio**: Keep checked to preserve proportions
   - **Output Format**: Choose from JPEG, PNG, WEBP, BMP, TIFF, GIF
   - **Quality**: Adjust slider (1-100) - higher = better quality, larger file

4. **Preview (Optional)**
   - Click "Preview First Image" to see how settings will affect your images
   - Shows original vs. resized dimensions
   - Helps verify settings before batch processing

5. **Start Batch Resize**
   - Click "Start Batch Resize"
   - Watch progress bar and status updates
   - Wait for completion message

6. **View Results**
   - Navigate to output folder
   - All images resized and converted as specified
   - Original folder structure maintained

## Use Cases

### Web Optimization
Resize large photos for faster website loading:
- Width: 1920px
- Quality: 85
- Format: JPEG or WEBP
- Maintain Aspect Ratio: ✓

### Social Media
Prepare images for Instagram, Facebook, etc.:
- Width: 1080px
- Quality: 90
- Format: JPEG
- Maintain Aspect Ratio: ✓

### Email Attachments
Reduce file size for email sharing:
- Width: 800px
- Quality: 80
- Format: JPEG
- Maintain Aspect Ratio: ✓

### Thumbnails
Create thumbnail versions:
- Width: 300px
- Height: 300px
- Quality: 85
- Format: JPEG
- Maintain Aspect Ratio: ✓ (or ✗ for cropped thumbnails)

### Print Preparation
Resize for specific print dimensions:
- Width: 3000px (for 10" at 300 DPI)
- Quality: 95
- Format: TIFF or PNG
- Maintain Aspect Ratio: ✓

## Supported Image Formats

**Input Formats** (can read):
- JPEG (.jpg, .jpeg)
- PNG (.png)
- WEBP (.webp)
- BMP (.bmp)
- TIFF (.tiff, .tif)
- GIF (.gif)

**Output Formats** (can save):
- JPEG - Best for photos, good compression
- PNG - Lossless, supports transparency
- WEBP - Modern format, excellent compression
- BMP - Uncompressed
- TIFF - High quality, printing
- GIF - Animations, limited colors

## Technical Details

### Image Processing

- **Resampling Algorithm**: Lanczos (high-quality downsampling)
- **Aspect Ratio Calculation**: Automatic when width OR height specified
- **RGBA Handling**: Automatic conversion to RGB for JPEG format
- **Transparency**: Preserved for PNG/WEBP, white background for JPEG

### Performance

- Multi-threaded processing (GUI remains responsive)
- Optimized I/O operations
- Memory-efficient image handling
- Progress updates every image

### File Handling

- Maintains folder structure from input to output
- Automatically creates output directories
- Skips unsupported files without errors
- Error handling for corrupt images

## Module Structure

### `image_processor.py`
Core image processing module with:
- `ImageProcessor` class
- Batch resize functionality
- Dimension calculation
- Format conversion
- Quality optimization

### `batch_resizer_gui.py`
GUI application with:
- tkinter interface
- Folder browsing
- Preview functionality
- Progress tracking
- Threading for responsive UI

## Tips & Best Practices

1. **Quality Settings**
   - JPEG: 85-95 for web, 95+ for print
   - PNG: Quality setting doesn't apply (lossless)
   - WEBP: 80-90 for great quality and compression

2. **Aspect Ratio**
   - Keep "Maintain Aspect Ratio" checked to avoid distortion
   - Specify both width and height to fit within bounds
   - Specify only one dimension for proportional scaling

3. **Format Selection**
   - Use JPEG for photos (smaller files)
   - Use PNG for graphics, logos, transparency
   - Use WEBP for modern web (best compression)

4. **Large Batches**
   - Process 100s or 1000s of images efficiently
   - Monitor disk space in output folder
   - Progress updates show current file

5. **Testing**
   - Use preview before batch processing
   - Test with a small subset first
   - Check one resized image before processing all

## Troubleshooting

### "No supported images found"
- Ensure input folder contains JPEG, PNG, or other supported formats
- Check file extensions match supported formats
- Verify files aren't corrupted

### "Please enter valid dimensions"
- Enter numbers only in width/height fields
- At least one dimension must be specified
- Don't include "px" or other units

### Application won't start
- Verify Python 3.7+ is installed: `python --version`
- Install Pillow: `pip install Pillow`
- Check for error messages in terminal

### Images look blurry
- Increase quality slider (90-100)
- Don't upscale images (resize smaller, not larger)
- Use PNG or TIFF for lossless quality

### Processing is slow
- Normal for large images or large batches
- Check available RAM and disk space
- Consider processing in smaller batches

## Development

### Requirements
- Python 3.7+
- Pillow 10.0.0+
- tkinter (usually included with Python)

### Running from Source
```bash
python batch_resizer_gui.py
```

### Code Structure
```
batch-image-resizer/
├── batch_resizer_gui.py    # Main GUI application
├── image_processor.py      # Core image processing
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## License

This project is open source and available for personal and commercial use.

## Contributing

Contributions welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## Future Enhancements

Potential features for future versions:
- Batch watermarking
- Image filters and effects
- Automatic optimization presets
- Command-line interface
- Drag-and-drop support
- Multi-language support
- Image format analysis
- Batch rename functionality

## Support

For issues, questions, or suggestions:
- Create an issue in the repository
- Check existing issues for solutions
- Review this README for common questions

---

**Made with Python, Pillow, and tkinter**

*Fast. Local. Efficient.*
