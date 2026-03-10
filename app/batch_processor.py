from typing import List, Callable, Optional
import os
from app.ocr_engine import extract_text
from app.image_processor import preprocess_image
from app.pdf_processor import extract_pages_as_images


class BatchProcessor:
    """Processor to handle batch OCR jobs for images and PDFs."""

    def __init__(self, progress_callback: Optional[Callable[[int, int], None]] = None):
        """Initialize the BatchProcessor.
        
        Args:
            progress_callback: An optional function to call with progress 
                updates (current, total).
        """
        self.progress_callback = progress_callback

    def process_images(self, image_paths: List[str], temp_dir: str = "temp") -> List[str]:
        """Process a list of image files: pre-process and then extract text.
        
        Args:
            image_paths: List of paths to the image files.
            temp_dir: Directory to save pre-processed images.
            
        Returns:
            List of extracted text from each image.
        """
        if not os.path.exists(temp_dir):
            os.makedirs(temp_dir)
            
        results = []
        total = len(image_paths)
        
        for i, path in enumerate(image_paths):
            # 1. Pre-process
            processed_path = os.path.join(temp_dir, f"processed_{os.path.basename(path)}")
            preprocess_image(path, processed_path)
            
            # 2. Extract Text
            text = extract_text(processed_path)
            results.append(text)
            
            # 3. Progress Update
            if self.progress_callback:
                self.progress_callback(i + 1, total)
                
        return results

    def process_pdf(self, pdf_path: str, temp_dir: str = "temp") -> List[str]:
        """Process a PDF file: extract pages as images, pre-process, and extract text.
        
        Args:
            pdf_path: Path to the PDF file.
            temp_dir: Directory to save intermediate files.
            
        Returns:
            List of extracted text from each page.
        """
        # 1. Extract pages as images
        pdf_temp_dir = os.path.join(temp_dir, "pdf_pages")
        image_paths = extract_pages_as_images(pdf_path, pdf_temp_dir)
        
        # 2. Process extracted images
        processed_temp_dir = os.path.join(temp_dir, "processed_pages")
        return self.process_images(image_paths, processed_temp_dir)
