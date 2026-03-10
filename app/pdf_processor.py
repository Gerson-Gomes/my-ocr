import fitz  # PyMuPDF
import os
from typing import List


def extract_pages_as_images(pdf_path: str, output_dir: str) -> List[str]:
    """Extract each page of a PDF as a separate image file.
    
    Args:
        pdf_path: Path to the PDF file.
        output_dir: Directory to save the extracted images.
        
    Returns:
        List of paths to the extracted image files.
        
    Raises:
        FileNotFoundError: If the PDF file does not exist.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found at: {pdf_path}")
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    doc = fitz.open(pdf_path)
    image_paths = []
    
    for i in range(len(doc)):
        page = doc.load_page(i)
        pix = page.get_pixmap()
        image_path = os.path.join(output_dir, f"page_{i+1}.png")
        pix.save(image_path)
        image_paths.append(image_path)
    
    doc.close()
    return image_paths
