"""
Command-Line Interface for Image Resizer Tool
"""

import argparse
import sys
from image_resizer import ImageResizer


def main():
    parser = argparse.ArgumentParser(
        description='Image Resizer Tool - Resize images with various options',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Resize to specific width (maintains aspect ratio)
  python cli_resizer.py input.jpg output.jpg --width 800
  
  # Resize to specific dimensions
  python cli_resizer.py input.jpg output.jpg --width 800 --height 600
  
  # Scale by percentage
  python cli_resizer.py input.jpg output.jpg --scale 50
  
  # Batch resize all images in a folder
  python cli_resizer.py --batch input_folder output_folder --width 1024
  
  # Get image information
  python cli_resizer.py --info input.jpg
        '''
    )
    
    # Input/Output arguments
    parser.add_argument('input', nargs='?', help='Input image path or folder (for batch mode)')
    parser.add_argument('output', nargs='?', help='Output image path or folder (for batch mode)')
    
    # Dimension arguments
    parser.add_argument('-w', '--width', type=int, help='Target width in pixels')
    parser.add_argument('--height', type=int, help='Target height in pixels')
    parser.add_argument('-s', '--scale', type=float, help='Scale percentage (e.g., 50 for 50%%)')
    
    # Options
    parser.add_argument('--no-aspect', action='store_true', 
                       help='Do not maintain aspect ratio')
    parser.add_argument('-q', '--quality', type=int, default=95, 
                       help='JPEG quality (1-100, default: 95)')
    
    # Modes
    parser.add_argument('-b', '--batch', action='store_true', 
                       help='Batch resize all images in a folder')
    parser.add_argument('-i', '--info', action='store_true',
                       help='Display image information')
    
    args = parser.parse_args()
    
    resizer = ImageResizer()
    
    # Info mode
    if args.info:
        if not args.input:
            print("Error: Input image path required for --info mode")
            sys.exit(1)
        
        info = resizer.get_image_info(args.input)
        if info:
            print("\n=== Image Information ===")
            print(f"Path: {info['path']}")
            print(f"Format: {info['format']}")
            print(f"Mode: {info['mode']}")
            print(f"Size: {info['width']} x {info['height']} pixels")
        else:
            print("Failed to read image information")
            sys.exit(1)
        return
    
    # Validate input/output
    if not args.input or not args.output:
        print("Error: Both input and output paths are required")
        parser.print_help()
        sys.exit(1)
    
    # Validate dimensions
    if not args.width and not args.height and not args.scale:
        print("Error: Specify at least one of: --width, --height, or --scale")
        parser.print_help()
        sys.exit(1)
    
    # Batch mode
    if args.batch:
        print(f"\n=== Batch Resize ===")
        print(f"Input folder: {args.input}")
        print(f"Output folder: {args.output}")
        print("Processing...")
        
        results = resizer.batch_resize(
            args.input,
            args.output,
            width=args.width,
            height=args.height,
            scale_percent=args.scale,
            maintain_aspect_ratio=not args.no_aspect,
            quality=args.quality
        )
        
        print(f"\n=== Results ===")
        print(f"Success: {results['success']}")
        print(f"Failed: {results['failed']}")
        if results['errors']:
            print(f"Errors: {', '.join(results['errors'])}")
    
    # Single image mode
    else:
        print(f"\n=== Resizing Image ===")
        print(f"Input: {args.input}")
        print(f"Output: {args.output}")
        
        success = resizer.resize_image(
            args.input,
            args.output,
            width=args.width,
            height=args.height,
            scale_percent=args.scale,
            maintain_aspect_ratio=not args.no_aspect,
            quality=args.quality
        )
        
        if success and resizer.last_operation:
            op = resizer.last_operation
            print(f"\n✓ Success!")
            print(f"Original size: {op['original_size'][0]} x {op['original_size'][1]}")
            print(f"New size: {op['new_size'][0]} x {op['new_size'][1]}")
            print(f"Scale factor: {op['scale_factor'][0]:.2f}x, {op['scale_factor'][1]:.2f}x")
        else:
            print("\n✗ Failed to resize image")
            sys.exit(1)


if __name__ == "__main__":
    main()
