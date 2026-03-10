from PIL import Image, ImageDraw, ImageFont

def create_image(text, path):
    img = Image.new('RGB', (200, 100), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    # Use default font
    d.text((10, 10), text, fill=(0, 0, 0))
    img.save(path)

if __name__ == "__main__":
    create_image("Hello World", "tests/sample_hello.png")
