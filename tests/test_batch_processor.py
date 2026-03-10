import pytest
from unittest.mock import MagicMock, patch
from app.batch_processor import BatchProcessor
import os

def test_process_images_success():
    # Mock dependencies
    mock_preprocess = MagicMock(return_value=MagicMock())
    mock_extract_text = MagicMock(return_value="Extracted Text")
    
    image_paths = ["image1.png", "image2.png"]
    
    with patch('app.batch_processor.preprocess_image', mock_preprocess), \
         patch('app.batch_processor.extract_text', mock_extract_text):
        
        processor = BatchProcessor()
        results = processor.process_images(image_paths)
        
        assert len(results) == 2
        assert results[0] == "Extracted Text"
        assert mock_preprocess.call_count == 2
        assert mock_extract_text.call_count == 2

def test_process_pdf_success():
    mock_extract_pages = MagicMock(return_value=["page1.png", "page2.png"])
    mock_preprocess = MagicMock(return_value=MagicMock())
    mock_extract_text = MagicMock(return_value="Page Text")
    
    with patch('app.batch_processor.extract_pages_as_images', mock_extract_pages), \
         patch('app.batch_processor.preprocess_image', mock_preprocess), \
         patch('app.batch_processor.extract_text', mock_extract_text):
        
        processor = BatchProcessor()
        results = processor.process_pdf("sample.pdf", "temp_dir")
        
        assert len(results) == 2
        assert results[0] == "Page Text"
        assert mock_extract_pages.called
        assert mock_preprocess.call_count == 2

def test_progress_tracking():
    mock_preprocess = MagicMock()
    mock_extract_text = MagicMock()
    
    image_paths = ["image1.png", "image2.png", "image3.png"]
    
    progress_updates = []
    def progress_callback(current, total):
        progress_updates.append((current, total))
        
    with patch('app.batch_processor.preprocess_image', mock_preprocess), \
         patch('app.batch_processor.extract_text', mock_extract_text):
        
        processor = BatchProcessor(progress_callback=progress_callback)
        processor.process_images(image_paths)
        
        assert len(progress_updates) == 3
        assert progress_updates[0] == (1, 3)
        assert progress_updates[2] == (3, 3)

def test_directory_creation(tmp_path):
    mock_preprocess = MagicMock()
    mock_extract_text = MagicMock()
    
    temp_dir = tmp_path / "new_temp_dir"
    
    with patch('app.batch_processor.preprocess_image', mock_preprocess), \
         patch('app.batch_processor.extract_text', mock_extract_text):
        
        processor = BatchProcessor()
        processor.process_images(["image1.png"], temp_dir=str(temp_dir))
        
        assert os.path.exists(temp_dir)
