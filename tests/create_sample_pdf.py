from PIL import Image
import os

def create_sample_pdf(path):
    img1 = Image.new('RGB', (200, 100), color=(255, 255, 255))
    img2 = Image.new('RGB', (200, 100), color=(200, 200, 200))
    img1.save(path, save_all=True, append_images=[img2])

if __name__ == "__main__":
    os.makedirs("tests", exist_ok=True)
    create_sample_pdf("tests/sample.pdf")
