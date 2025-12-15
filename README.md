# Image Resizer Tool

A powerful and easy-to-use image resizer tool for computer vision projects. Supports both CLI and GUI interfaces with batch processing capabilities.

## Features

- **Multiple Resize Modes**
  - Scale by percentage
  - Set specific width (maintains aspect ratio)
  - Set specific height (maintains aspect ratio)
  - Set both width and height (custom dimensions)

- **Batch Processing**
  - Resize entire folders of images at once
  - Progress tracking and error reporting

- **High-Quality Output**
  - LANCZOS resampling for best quality
  - Adjustable JPEG quality settings
  - Preserves image metadata

- **Supported Formats**
  - JPEG (.jpg, .jpeg)
  - PNG (.png)
  - BMP (.bmp)
  - GIF (.gif)
  - TIFF (.tiff)
  - WebP (.webp)

- **Two Interfaces**
  - Command-line interface (CLI) for automation
  - Graphical user interface (GUI) for ease of use

## Installation

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### GUI Mode (Recommended for beginners)

Launch the graphical interface:
```bash
python gui_resizer.py
```

Features:
- Browse for input image
- View image information
- Select resize mode (scale, width, height, or both)
- Adjust JPEG quality
- Single image or batch folder processing
- **Shows full output path** so you know where files are saved
- **"Open folder" button** to quickly find your resized images

**Where are files saved?** By default, resized images are saved in the **same folder as the input image** with `_resized` added to the filename. The GUI shows the full output path and offers to open the folder after resizing.

### CLI Mode (For automation)

**Basic Usage:**
```bash
python cli_resizer.py <input> <output> [options]
```

**Examples:**

1. Resize to specific width (maintains aspect ratio):
```bash
python cli_resizer.py input.jpg output.jpg --width 800
```

2. Resize to specific dimensions:
```bash
python cli_resizer.py input.jpg output.jpg --width 800 --height 600
```

3. Scale by percentage:
```bash
python cli_resizer.py input.jpg output.jpg --scale 50
```

4. Batch resize all images in a folder:
```bash
python cli_resizer.py --batch input_folder output_folder --width 1024
```

5. Get image information:
```bash
python cli_resizer.py --info input.jpg
```

6. Custom JPEG quality:
```bash
python cli_resizer.py input.jpg output.jpg --width 800 --quality 85
```

**CLI Options:**
- `-w, --width`: Target width in pixels
- `-h, --height`: Target height in pixels
- `-s, --scale`: Scale percentage (e.g., 50 for 50%)
- `--no-aspect`: Do not maintain aspect ratio
- `-q, --quality`: JPEG quality (1-100, default: 95)
- `-b, --batch`: Batch resize all images in a folder
- `-i, --info`: Display image information

### Python API

Use the `ImageResizer` class in your own Python code:

```python
from image_resizer import ImageResizer

# Create resizer instance
resizer = ImageResizer()

# Resize single image
resizer.resize_image(
    'input.jpg',
    'output.jpg',
    width=800,
    maintain_aspect_ratio=True,
    quality=95
)

# Batch resize
results = resizer.batch_resize(
    'input_folder',
    'output_folder',
    scale_percent=50,
    quality=90
)

# Get image info
info = resizer.get_image_info('input.jpg')
print(f"Size: {info['width']} x {info['height']}")
```

## Project Structure

```
Image__Resizer_Tool/
│
├── image_resizer.py    # Core resizer class with main functionality
├── cli_resizer.py      # Command-line interface
├── gui_resizer.py      # Graphical user interface (with scrollbar support)
├── requirements.txt    # Python dependencies (Pillow)
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## Computer Vision Applications

This tool is perfect for:
- **Dataset Preparation**: Standardize image sizes for ML/DL models
- **Data Augmentation**: Create multiple scaled versions of images
- **Preprocessing**: Resize images before feature extraction
- **Performance Optimization**: Reduce image sizes for faster processing
- **Batch Processing**: Process large image datasets efficiently

## Technical Details

- **Resampling Method**: LANCZOS (high-quality downsampling)
- **Aspect Ratio**: Automatically maintained unless specified otherwise
- **Quality Control**: Adjustable JPEG compression quality
- **Error Handling**: Comprehensive error checking and reporting
- **Memory Efficient**: Processes images one at a time

## Requirements

- Python 3.6 or higher
- Pillow (PIL) library

## Tips

1. **For best quality**: Use quality setting of 90-95 for JPEGs
2. **For smallest file size**: Use quality setting of 70-80 for JPEGs
3. **For web images**: Scale to 50-75% of original size
4. **For thumbnails**: Use fixed dimensions (e.g., 200x200)
5. **For datasets**: Use consistent dimensions across all images

## Future Enhancements

Potential features to add:
- Image cropping functionality
- Format conversion
- Watermark addition
- Image filters and effects
- Progress bar for batch operations
- Undo/redo functionality
- Command history in GUI

## License

This project is free to use for personal and educational purposes.

## Author

Created as part of a computer vision project portfolio.

## Contributing

Feel free to fork, modify, and submit pull requests!
