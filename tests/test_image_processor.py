import pytest
from app.image_processor import preprocess_image
from PIL import Image
import os

def test_preprocess_image_success(tmp_path):
    # Create a dummy colored image
    input_path = tmp_path / "input.png"
    img = Image.new('RGB', (100, 100), color=(100, 200, 50))
    img.save(input_path)
    
    output_path = tmp_path / "output.png"
    processed_img = preprocess_image(str(input_path), str(output_path))
    
    assert os.path.exists(output_path)
    assert processed_img.mode == 'L'  # Grayscale
    # Check if thresholding happened (values should be either 0 or 255)
    pixels = list(processed_img.getdata())
    assert all(p in [0, 255] for p in pixels)

def test_preprocess_image_invalid_file():
    with pytest.raises(FileNotFoundError):
        preprocess_image("non_existent_image.png", "output.png")
