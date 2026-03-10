import pytesseract
from PIL import Image
import os


def extract_text(image_path: str) -> str:
    """Extract text from an image file using Tesseract OCR.
    
    Args:
        image_path: Path to the image file.
        
    Returns:
        Extracted text as a string.
        
    Raises:
        FileNotFoundError: If the image file does not exist.
    """
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image file not found at: {image_path}")
    
    # Open the image using Pillow
    img = Image.open(image_path)
    
    # Extract text using pytesseract
    text = pytesseract.image_to_string(img)
    
    return text
