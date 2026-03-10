from app.ocr_engine import extract_text
from app.image_processor import preprocess_image
import os

def verify():
    input_img = "tests/sample_hello.png"
    processed_img = "tests/sample_hello_processed.png"
    
    print(f"Pre-processing {input_img}...")
    preprocess_image(input_img, processed_img)
    
    print(f"Extracting text from {processed_img}...")
    text = extract_text(processed_img)
    
    print("-" * 20)
    print(f"Extracted Text: {text.strip()}")
    print("-" * 20)
    
    if "HelloWorld" in "".join(text.split()):
        print("SUCCESS: OCR working correctly.")
    else:
        print("FAILURE: OCR output not as expected.")

if __name__ == "__main__":
    verify()
