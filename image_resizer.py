"""
Image Resizer Tool - Core Module
Provides functionality to resize images with various options
"""

from PIL import Image
import os
from typing import Tuple, Optional
from pathlib import Path


class ImageResizer:
    """Main class for image resizing operations"""
    
    SUPPORTED_FORMATS = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp'}
    
    def __init__(self):
        self.last_operation = None
    
    def resize_image(
        self,
        input_path: str,
        output_path: str,
        width: Optional[int] = None,
        height: Optional[int] = None,
        scale_percent: Optional[float] = None,
        maintain_aspect_ratio: bool = True,
        quality: int = 95
    ) -> bool:
        """
        Resize an image with various options
        
        Args:
            input_path: Path to input image
            output_path: Path to save resized image
            width: Target width in pixels (optional)
            height: Target height in pixels (optional)
            scale_percent: Scale by percentage (optional, e.g., 50 for 50%)
            maintain_aspect_ratio: Whether to maintain aspect ratio
            quality: JPEG quality (1-100)
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Validate input parameters
            if not input_path or not output_path:
                raise ValueError("Input and output paths are required")
            
            # Validate input file
            if not os.path.exists(input_path):
                raise FileNotFoundError(f"Input file not found: {input_path}")
            
            # Validate quality parameter
            if not (1 <= quality <= 100):
                raise ValueError(f"Quality must be between 1 and 100, got: {quality}")
            
            # Open image
            img = Image.open(input_path)
            original_size = img.size
            
            # Calculate new dimensions
            new_width, new_height = self._calculate_dimensions(
                original_size, width, height, scale_percent, maintain_aspect_ratio
            )
            
            # Resize image using high-quality resampling
            resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Create output directory if it doesn't exist
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            # Save image
            save_kwargs = {}
            if output_path.lower().endswith(('.jpg', '.jpeg')):
                save_kwargs['quality'] = quality
                save_kwargs['optimize'] = True
            
            resized_img.save(output_path, **save_kwargs)
            
            # Store operation details
            self.last_operation = {
                'input': input_path,
                'output': output_path,
                'original_size': original_size,
                'new_size': (new_width, new_height),
                'scale_factor': (new_width / original_size[0], new_height / original_size[1])
            }
            
            # Verify file was saved
            if not os.path.exists(output_path):
                print(f"Error: File was not saved to {output_path}")
                return False
            
            print(f"Successfully saved: {output_path}")
            return True
            
        except Exception as e:
            import traceback
            print(f"Error resizing image: {str(e)}")
            print(f"Input: {input_path}")
            print(f"Output: {output_path}")
            traceback.print_exc()
            return False
    
    def _calculate_dimensions(
        self,
        original_size: Tuple[int, int],
        width: Optional[int],
        height: Optional[int],
        scale_percent: Optional[float],
        maintain_aspect_ratio: bool
    ) -> Tuple[int, int]:
        """Calculate target dimensions based on provided parameters"""
        
        orig_width, orig_height = original_size
        
        # Validate original dimensions
        if orig_width <= 0 or orig_height <= 0:
            raise ValueError(f"Invalid original dimensions: {orig_width}x{orig_height}")
        
        # If scale percentage is provided
        if scale_percent is not None:
            if scale_percent <= 0:
                raise ValueError(f"Scale percentage must be positive, got: {scale_percent}")
            new_width = max(1, int(orig_width * scale_percent / 100))
            new_height = max(1, int(orig_height * scale_percent / 100))
            return new_width, new_height
        
        # If both width and height are provided
        if width is not None and height is not None:
            if width <= 0 or height <= 0:
                raise ValueError(f"Dimensions must be positive, got: {width}x{height}")
            return width, height
        
        # If only width is provided
        if width is not None:
            if width <= 0:
                raise ValueError(f"Width must be positive, got: {width}")
            new_width = width
            if maintain_aspect_ratio:
                new_height = max(1, int(orig_height * (width / orig_width)))
            else:
                new_height = orig_height
            return new_width, new_height
        
        # If only height is provided
        if height is not None:
            if height <= 0:
                raise ValueError(f"Height must be positive, got: {height}")
            new_height = height
            if maintain_aspect_ratio:
                new_width = max(1, int(orig_width * (height / orig_height)))
            else:
                new_width = orig_width
            return new_width, new_height
        
        # No dimensions provided, return original
        return orig_width, orig_height
    
    def batch_resize(
        self,
        input_folder: str,
        output_folder: str,
        width: Optional[int] = None,
        height: Optional[int] = None,
        scale_percent: Optional[float] = None,
        maintain_aspect_ratio: bool = True,
        quality: int = 95
    ) -> dict:
        """
        Resize all images in a folder
        
        Returns:
            dict: Statistics about the batch operation
        """
        results = {'success': 0, 'failed': 0, 'errors': []}
        
        if not os.path.exists(input_folder):
            print(f"Input folder not found: {input_folder}")
            return results
        
        # Create output folder if it doesn't exist
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)
        
        # Process all supported images
        for filename in os.listdir(input_folder):
            file_ext = Path(filename).suffix.lower()
            
            if file_ext in self.SUPPORTED_FORMATS:
                input_path = os.path.join(input_folder, filename)
                output_path = os.path.join(output_folder, filename)
                
                if self.resize_image(
                    input_path, output_path, width, height, 
                    scale_percent, maintain_aspect_ratio, quality
                ):
                    results['success'] += 1
                    print(f"✓ Resized: {filename}")
                else:
                    results['failed'] += 1
                    results['errors'].append(filename)
                    print(f"✗ Failed: {filename}")
        
        return results
    
    def get_image_info(self, image_path: str) -> Optional[dict]:
        """Get information about an image"""
        try:
            img = Image.open(image_path)
            return {
                'path': image_path,
                'format': img.format,
                'mode': img.mode,
                'size': img.size,
                'width': img.size[0],
                'height': img.size[1]
            }
        except Exception as e:
            print(f"Error reading image info: {str(e)}")
            return None


if __name__ == "__main__":
    # Example usage
    resizer = ImageResizer()
    
    # Example: Resize to specific width
    # resizer.resize_image('input.jpg', 'output.jpg', width=800)
    
    # Example: Scale by percentage
    # resizer.resize_image('input.jpg', 'output.jpg', scale_percent=50)
    
    print("Image Resizer Tool loaded successfully!")
    print(f"Supported formats: {', '.join(resizer.SUPPORTED_FORMATS)}")
