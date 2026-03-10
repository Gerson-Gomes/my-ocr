from PIL import Image
import os


def preprocess_image(input_path: str, output_path: str, threshold: int = 128) -> Image.Image:
    """Preprocess an image for better OCR results.
    - Converts to grayscale
    - Applies simple thresholding
    
    Args:
        input_path: Path to the input image.
        output_path: Path to save the processed image.
        threshold: Pixel value threshold for binarization.
        
    Returns:
        Processed PIL Image object.
        
    Raises:
        FileNotFoundError: If input file does not exist.
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input image not found at: {input_path}")
    
    # Open image
    img = Image.open(input_path)
    
    # Convert to grayscale
    img = img.convert('L')
    
    # Apply thresholding
    img = img.point(lambda p: 255 if p > threshold else 0)
    
    # Save output
    img.save(output_path)
    
    return img
