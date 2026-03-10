# Implementation Plan - Core OCR engine and PDF/image processing pipeline

## Phase 1: Environment Setup & OCR Integration [checkpoint: 4433c07]
- [x] Task: Set up Python development environment and install dependencies (FastAPI, pytesseract, PyMuPDF, Pillow) ea69433
- [x] Task: Implement basic Tesseract OCR wrapper for single image text extraction ec85137
    - [x] Write tests for basic text extraction
    - [x] Implement `ocr_engine.py` with `extract_text` function
- [x] Task: Implement image pre-processing pipeline (grayscale, thresholding) 34cbfc4
    - [x] Write tests for image pre-processing
    - [x] Implement `image_processor.py` with `preprocess_image` function
- [x] Task: Conductor - User Manual Verification 'Phase 1: Environment Setup & OCR Integration' (Protocol in workflow.md) 4433c07

## Phase 2: PDF & Batch Processing [checkpoint: 5df1825]
- [x] Task: Implement PDF page-to-image extraction using PyMuPDF 43a0853
    - [x] Write tests for PDF image extraction
    - [x] Implement `pdf_processor.py` with `extract_pages_as_images` function
- [x] Task: Implement batch processing logic with progress tracking 7353395
    - [x] Write tests for batch processing and progress reporting
    - [x] Implement `batch_processor.py` to coordinate PDF/image processing and OCR
- [x] Task: Implement Markdown output formatter 5fe9187
    - [x] Write tests for Markdown formatting
    - [x] Implement `markdown_formatter.py`
- [x] Task: Conductor - User Manual Verification 'Phase 2: PDF & Batch Processing' (Protocol in workflow.md) 5df1825

## Phase 3: API Integration & Finalization [checkpoint: 73ca78e]
- [x] Task: Create FastAPI endpoints for uploading PDFs/images and starting OCR jobs d9aecb0
    - [x] Write integration tests for API endpoints
    - [x] Implement `main.py` with upload and status endpoints
- [x] Task: Finalize real-time progress tracking via API 9f03f7c
    - [x] Write tests for real-time status updates
    - [x] Implement async processing and status polling
- [x] Task: Conductor - User Manual Verification 'Phase 3: API Integration & Finalization' (Protocol in workflow.md) 73ca78e

## Phase: Review Fixes
- [x] Task: Apply review suggestions 7d567c0