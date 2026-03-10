from PIL import Image, ImageDraw
import os

def create_sample_pdf(path):
    # Page 1
    img1 = Image.new('RGB', (200, 100), color=(255, 255, 255))
    d1 = ImageDraw.Draw(img1)
    d1.text((10, 10), "This is Page 1 text.", fill=(0, 0, 0))
    
    # Page 2
    img2 = Image.new('RGB', (200, 100), color=(255, 255, 255))
    d2 = ImageDraw.Draw(img2)
    d2.text((10, 10), "This is Page 2 text.", fill=(0, 0, 0))
    
    img1.save(path, save_all=True, append_images=[img2])

if __name__ == "__main__":
    os.makedirs("tests", exist_ok=True)
    create_sample_pdf("tests/sample.pdf")
