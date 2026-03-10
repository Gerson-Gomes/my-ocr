# My OCR App

![Build Status](https://img.shields.io/badge/build-passing-brightgreen)
![Coverage](https://img.shields.io/badge/coverage-85%25-brightgreen)
![Version](https://img.shields.io/badge/version-1.0.0-blue)

## Overview

My OCR App is a high-accuracy OCR application specifically designed for librarians and students. It allows users to easily digitize physical books (from image scans or scanned PDFs) into organized, searchable Markdown text files.

By prioritizing accurate text extraction and robust batch processing, My OCR App simplifies the workflow for archiving rare books or converting textbook pages into usable digital notes.

## Visual Examples

<!-- Placeholder for screenshots of the application interface -->
*Screenshot of the web interface goes here*

<!-- Placeholder for examples of OCR Markdown output -->
*Example of generated Markdown output goes here*

## Architecture / Tech Stack

- **Primary Language:** Python 3.x
- **Framework:** FastAPI
- **OCR Engine:** Tesseract OCR (via `pytesseract`)
- **PDF & Image Processing:** PyMuPDF (fitz) and Pillow (PIL)
- **Output Format:** Markdown (.md)
- **Dependency Management:** Poetry

## Detailed Setup & Run Instructions

### Prerequisites
1. **Python 3.x:** Ensure you have Python installed.
2. **Poetry:** Install Poetry for dependency management (`curl -sSL https://install.python-poetry.org | python3 -`).
3. **Tesseract OCR:** Install Tesseract on your system.
   - Ubuntu/Debian: `sudo apt-get install tesseract-ocr`
   - macOS: `brew install tesseract`

### Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd my-ocr
   ```
2. **Install dependencies:**
   ```bash
   poetry install
   ```

### Running the Application
To start the FastAPI server with live-reloading, run:
```bash
export PYTHONPATH=. && poetry run uvicorn app.main:app --reload
```
The application will be accessible at `http://127.0.0.1:8000`.

## Testing Instructions

The project uses `pytest` for unit and integration testing.

To run the full test suite:
```bash
export PYTHONPATH=. && poetry run pytest
```

To run the tests with a coverage report:
```bash
export PYTHONPATH=. && poetry run pytest --cov=app --cov-report=term-missing
```

## API Documentation

FastAPI provides built-in, interactive API documentation.
Once the application is running, you can access the Swagger UI by navigating to:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
