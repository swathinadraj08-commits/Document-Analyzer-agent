"""
Image processor with OCR capabilities using pytesseract.
"""

import os
from typing import Dict, Any
from . import BaseProcessor

try:
    from PIL import Image
    import pytesseract
except ImportError:
    Image = None
    pytesseract = None


class ImageProcessor(BaseProcessor):
    """Processor for images with OCR capabilities."""

    def __init__(self):
        """Initialize Image processor."""
        if Image is None or pytesseract is None:
            raise ImportError(
                "Pillow and pytesseract are required for image processing. "
                "Install with: pip install Pillow pytesseract"
            )

    def is_supported(self, file_path: str) -> bool:
        """Check if file is an image."""
        supported_formats = ('.png', '.jpg', '.jpeg', '.tiff', '.bmp', '.gif')
        return file_path.lower().endswith(supported_formats)

    def extract_text(self, file_path: str) -> str:
        """
        Extract text from image using OCR.

        Args:
            file_path: Path to image file

        Returns:
            Extracted text content from OCR
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        try:
            # Open image
            image = Image.open(file_path)

            # Perform OCR
            text = pytesseract.image_to_string(image)

            return text.strip()

        except Exception as e:
            raise Exception(f"Failed to extract text from image: {e}")

    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """
        Extract metadata from image.

        Args:
            file_path: Path to image file

        Returns:
            Dictionary containing image metadata. May include an 'error'
            key if metadata extraction fails.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        metadata = {
            'file_path': file_path,
            'file_size': os.path.getsize(file_path),
            'file_type': 'Image'
        }

        try:
            image = Image.open(file_path)
            
            metadata['format'] = image.format
            metadata['mode'] = image.mode
            metadata['width'] = image.width
            metadata['height'] = image.height
            metadata['size'] = image.size

            # Extract EXIF data if available
            if hasattr(image, '_getexif') and image._getexif():
                exif_data = image._getexif()
                metadata['exif'] = {k: str(v) for k, v in exif_data.items() if v}

        except Exception as e:
            metadata['error'] = str(e)

        return metadata
