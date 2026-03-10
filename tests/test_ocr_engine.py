import pytest
from app.ocr_engine import extract_text
import os

def test_extract_text_success():
    # Use the sample image we created
    image_path = "tests/sample_hello.png"
    text = extract_text(image_path)
    # The output might have some whitespace or newlines
    # Adjust for common OCR variations on simple images
    normalized_text = "".join(text.split())
    assert "HelloWorld" in normalized_text

def test_extract_text_invalid_file():
    with pytest.raises(FileNotFoundError):
        extract_text("non_existent_image.png")
