import pytest
from app.pdf_processor import extract_pages_as_images
import os
import shutil

def test_extract_pages_as_images_success(tmp_path):
    pdf_path = "tests/sample.pdf"
    output_dir = tmp_path / "extracted_images"
    
    image_paths = extract_pages_as_images(pdf_path, str(output_dir))
    
    assert os.path.exists(output_dir)
    assert len(image_paths) == 2
    for path in image_paths:
        assert os.path.exists(path)
        assert path.endswith(".png")

def test_extract_pages_as_images_invalid_file():
    with pytest.raises(FileNotFoundError):
        extract_pages_as_images("non_existent.pdf", "output")
