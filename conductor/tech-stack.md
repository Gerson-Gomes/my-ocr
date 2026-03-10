# Tech Stack: My OCR App

## 1. Core Languages & Runtimes
- **Primary Language:** Python 3.x
- **Runtime:** CPython

## 2. Backend & OCR Engine
- **Framework:** **FastAPI** (Python) for a high-performance web-based backend.
- **OCR Engine:** **Tesseract OCR** (Open-source) - the industry standard for text extraction.
- **OCR Library:** **pytesseract** - Python wrapper for Tesseract.

## 3. PDF & Image Processing
- **PDF Manipulation:** **PyMuPDF (fitz)** - for efficient extraction of images from scanned PDFs and page-by-page processing.
- **Image Processing:** **Pillow (PIL)** - for pre-processing images (e.g., grayscale, thresholding) to improve OCR accuracy.

## 4. Documentation & Output
- **Output Format:** **Markdown (.md)** - structured text files compatible with standard editors and Obsidian.
- **API Documentation:** **Swagger UI** (built-in with FastAPI) for interactive API testing.

## 5. Development & Tooling
- **Package Manager:** **pip** (Standard) or **Poetry** (Advanced dependency management).
- **Style Guide:** **PEP 8** for Python code consistency.
- **Testing:** **pytest** for unit and integration testing.