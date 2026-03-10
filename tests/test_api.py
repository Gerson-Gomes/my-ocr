from fastapi.testclient import TestClient
from app.main import app
import pytest
import os

client = TestClient(app)

def test_upload_pdf_success():
    # Create a dummy PDF file
    pdf_path = "tests/test_api.pdf"
    from PIL import Image
    img = Image.new('RGB', (100, 100), color=(255, 255, 255))
    img.save(pdf_path, save_all=True)
    
    with open(pdf_path, "rb") as f:
        response = client.post("/upload/pdf", files={"file": ("test.pdf", f, "application/pdf")})
    
    assert response.status_code == 200
    assert "job_id" in response.json()
    os.remove(pdf_path)

def test_upload_invalid_file():
    response = client.post("/upload/pdf", files={"file": ("test.txt", b"Hello", "text/plain")})
    assert response.status_code == 400
    assert "Only PDF files are supported" in response.json()["detail"]

def test_get_status_invalid():
    response = client.get("/status/invalid_job")
    assert response.status_code == 404

def test_full_ocr_flow():
    # Create a dummy PDF with text
    pdf_path = "tests/test_flow.pdf"
    from PIL import Image, ImageDraw
    img = Image.new('RGB', (200, 100), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    d.text((10, 10), "API Flow Test", fill=(0, 0, 0))
    img.save(pdf_path, save_all=True)
    
    with open(pdf_path, "rb") as f:
        response = client.post("/upload/pdf", files={"file": ("test.pdf", f, "application/pdf")})
    
    assert response.status_code == 200
    job_id = response.json()["job_id"]
    
    # Wait for completion (poll)
    import time
    max_retries = 10
    while max_retries > 0:
        status_resp = client.get(f"/status/{job_id}")
        if status_resp.json()["status"] == "completed":
            break
        time.sleep(0.5)
        max_retries -= 1
        
    assert status_resp.json()["status"] == "completed"
    assert status_resp.json()["progress"] == status_resp.json()["total"]
    assert status_resp.json()["total"] > 0
    # Check for some parts of the text, allowing for minor OCR errors
    result_text = "".join(status_resp.json()["result"].split())
    assert "Page1" in result_text
    assert "Test" in result_text
    os.remove(pdf_path)
