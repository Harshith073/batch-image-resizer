# Usage Examples

This document provides practical examples for using the Batch Image Resizer.

## GUI Examples

### Example 1: Resize Photos for Web

**Scenario**: You have 500 high-resolution photos from a camera and want to resize them for a website.

**Steps**:
1. Run `python batch_resizer_gui.py`
2. Input Folder: `/home/user/photos/original`
3. Output Folder: `/home/user/photos/web`
4. Width: `1920`
5. Height: (leave empty)
6. Maintain Aspect Ratio: ✓
7. Output Format: `JPEG`
8. Quality: `85`
9. Click "Preview First Image" to verify
10. Click "Start Batch Resize"

**Result**: All photos resized to 1920px wide, maintaining aspect ratio, optimized for web.

---

### Example 2: Create Thumbnails

**Scenario**: Generate small thumbnails from a folder of product images.

**Steps**:
1. Run `python batch_resizer_gui.py`
2. Input Folder: `/home/user/products`
3. Output Folder: `/home/user/products/thumbnails`
4. Width: `300`
5. Height: `300`
6. Maintain Aspect Ratio: ✓ (images fit within 300x300)
7. Output Format: `JPEG`
8. Quality: `85`
9. Click "Start Batch Resize"

**Result**: Thumbnails created at max 300x300px size.

---

### Example 3: Convert PNG to JPEG

**Scenario**: Convert a folder of PNG screenshots to JPEG to save space.

**Steps**:
1. Run `python batch_resizer_gui.py`
2. Input Folder: `/home/user/screenshots`
3. Output Folder: `/home/user/screenshots/jpeg`
4. Width: (leave empty to keep original size)
5. Height: (leave empty)
6. Width: `1920` (if you want to resize as well)
7. Output Format: `JPEG`
8. Quality: `90`
9. Click "Start Batch Resize"

**Result**: All PNGs converted to JPEG (transparent areas become white).

---

## CLI Examples

### Example 1: Quick Web Resize

Resize all images to 1920px width:

```bash
python batch_resizer_cli.py ./photos ./photos_web -w 1920 -q 85
```

---

### Example 2: Create Square Thumbnails

Create 500x500px thumbnails without maintaining aspect ratio:

```bash
python batch_resizer_cli.py ./images ./thumbnails -w 500 -h 500 --no-aspect -q 80
```

---

### Example 3: Convert to WebP

Convert images to WebP format with high quality:

```bash
python batch_resizer_cli.py ./jpeg_images ./webp_images -w 1920 -f WEBP -q 90
```

---

### Example 4: Prepare for Email

Resize images for email (smaller file size):

```bash
python batch_resizer_cli.py ./originals ./email_ready -w 800 -q 75 -f JPEG
```

---

### Example 5: Print Preparation

Resize for 8x10" print at 300 DPI (2400x3000px):

```bash
python batch_resizer_cli.py ./photos ./print_ready -w 2400 -h 3000 -q 100 -f TIFF
```

---

### Example 6: Batch Process in Quiet Mode

Process without progress output (useful for scripts):

```bash
python batch_resizer_cli.py ./input ./output -w 1200 -q 85 --quiet
```

---

## Common Workflows

### Workflow 1: Photography Workflow

**Goal**: Process RAW exports for portfolio website

1. Export from Lightroom/RAW processor as JPEG
2. Use Batch Resizer:
   - Width: 2560px (for retina displays)
   - Quality: 90
   - Format: JPEG
3. Upload to website

---

### Workflow 2: E-commerce Product Images

**Goal**: Create multiple sizes for online store

**Run 1 - Full Size**:
```bash
python batch_resizer_cli.py ./products ./products_full -w 2000 -q 95 -f JPEG
```

**Run 2 - Medium**:
```bash
python batch_resizer_cli.py ./products ./products_medium -w 800 -q 90 -f JPEG
```

**Run 3 - Thumbnails**:
```bash
python batch_resizer_cli.py ./products ./products_thumb -w 300 -q 85 -f JPEG
```

---

### Workflow 3: Social Media Preparation

**Instagram Posts** (1080x1080):
```bash
python batch_resizer_cli.py ./photos ./instagram -w 1080 -h 1080 -q 90
```

**Facebook Cover** (820px wide):
```bash
python batch_resizer_cli.py ./covers ./facebook -w 820 -q 90
```

**Twitter/X Posts** (1200px wide):
```bash
python batch_resizer_cli.py ./tweets ./twitter -w 1200 -q 85
```

---

## Tips & Tricks

### Tip 1: Test Before Batch Processing

Always use the Preview function or process a small test folder first to verify settings.

### Tip 2: Organize Output Folders

Create descriptive output folder names:
- `photos_web_1920px`
- `thumbnails_300px`
- `print_ready_300dpi`

### Tip 3: Quality vs. File Size

| Use Case | Recommended Quality |
|----------|-------------------|
| Web display | 80-85 |
| High-quality web | 90-95 |
| Print | 95-100 |
| Thumbnails | 75-85 |
| Archival | 95-100 (or PNG/TIFF) |

### Tip 4: Format Selection

| Format | Best For |
|--------|----------|
| JPEG | Photos, web, smaller file sizes |
| PNG | Graphics, logos, transparency needed |
| WEBP | Modern web, best compression |
| TIFF | Print, archival, professional work |
| BMP | Uncompressed, compatibility |

### Tip 5: Batch Processing Large Collections

For 1000+ images:
1. Ensure sufficient disk space (calculate: avg_file_size × count)
2. Close other applications
3. Monitor progress through the GUI/CLI
4. Process overnight if needed

### Tip 6: Maintaining Folder Structure

The tool preserves subfolder structure:

```
Input:
  photos/
    ├── 2023/
    │   ├── january/
    │   └── february/
    └── 2024/
        └── january/

Output:
  photos_resized/
    ├── 2023/
    │   ├── january/  (resized images)
    │   └── february/ (resized images)
    └── 2024/
        └── january/  (resized images)
```

---

## Troubleshooting Examples

### Problem: Images too blurry

**Solution**:
- Increase quality to 95+
- Don't upscale (make images larger than original)
- Use PNG/TIFF for lossless quality

### Problem: Files too large

**Solution**:
- Reduce quality to 75-80
- Use WEBP instead of JPEG (better compression)
- Reduce dimensions further

### Problem: Colors look wrong

**Solution**:
- Check original image format
- JPEG preserves color well
- Ensure proper color profile in original

---

## Automation Scripts

### Bash Script - Multiple Size Generation

```bash
#!/bin/bash
# Generate multiple sizes from one source

INPUT="./originals"
FORMATS=("large:2000" "medium:1200" "small:600" "thumb:300")

for format in "${FORMATS[@]}"; do
    IFS=':' read -r name size <<< "$format"
    echo "Creating $name size ($size px)..."
    python batch_resizer_cli.py "$INPUT" "./output_$name" -w "$size" -q 85
done

echo "All sizes created!"
```

### Python Script - Conditional Processing

```python
#!/usr/bin/env python3
# Resize only images larger than 2000px

import os
from PIL import Image
from image_processor import ImageProcessor

input_dir = "./large_photos"
output_dir = "./resized_photos"
max_width = 1920

for root, _, files in os.walk(input_dir):
    for file in files:
        path = os.path.join(root, file)
        if ImageProcessor.is_supported_image(path):
            info = ImageProcessor.get_image_info(path)
            if info and info['width'] > max_width:
                rel_path = os.path.relpath(path, input_dir)
                output_path = os.path.join(output_dir, rel_path)
                print(f"Resizing {file}: {info['width']}px -> {max_width}px")
                ImageProcessor.resize_image(
                    path, output_path,
                    width=max_width,
                    quality=90,
                    output_format='JPEG'
                )
            else:
                print(f"Skipping {file}: already small enough")
```

---

## Advanced Use Cases

### Use Case 1: Progressive Web Images

Create multiple sizes for responsive images:

```bash
# 2x retina
python batch_resizer_cli.py ./src ./dist/2x -w 2880 -q 85

# 1x standard
python batch_resizer_cli.py ./src ./dist/1x -w 1440 -q 85

# Mobile
python batch_resizer_cli.py ./src ./dist/mobile -w 720 -q 80
```

Then use in HTML:
```html
<img srcset="dist/mobile/image.jpg 720w,
             dist/1x/image.jpg 1440w,
             dist/2x/image.jpg 2880w"
     sizes="(max-width: 768px) 720px,
            (max-width: 1440px) 1440px,
            2880px"
     src="dist/1x/image.jpg">
```

### Use Case 2: Video Thumbnail Generation

Extract frames from videos (using ffmpeg) then resize:

```bash
# Extract frames (requires ffmpeg)
ffmpeg -i video.mp4 -vf fps=1 frames/frame_%04d.jpg

# Resize thumbnails
python batch_resizer_cli.py ./frames ./thumbnails -w 400 -h 225 -q 80
```

---

**More examples and use cases welcome! Submit your workflows via pull request.**
