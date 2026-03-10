from fastapi import FastAPI, UploadFile, File, BackgroundTasks, HTTPException
import uuid
import os
import shutil
from app.batch_processor import BatchProcessor
from app.markdown_formatter import format_text_to_markdown


app = FastAPI(title="My OCR App")

# In-memory job storage
jobs = {}


@app.post("/upload/pdf")
async def upload_pdf(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    """Upload a scanned PDF file and start an OCR job in the background.
    
    Args:
        background_tasks: FastAPI BackgroundTasks object.
        file: The uploaded PDF file.
        
    Returns:
        A dictionary containing the job_id.
        
    Raises:
        HTTPException: If the file is not a PDF.
    """
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
    
    job_id = str(uuid.uuid4())
    jobs[job_id] = {"status": "starting", "progress": 0, "total": 0, "result": None}
    
    # Save the file temporarily
    upload_dir = "uploads"
    if not os.path.exists(upload_dir):
        os.makedirs(upload_dir)
        
    file_path = os.path.join(upload_dir, f"{job_id}.pdf")
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Start background task
    background_tasks.add_task(run_ocr_job, job_id, file_path)
    
    return {"job_id": job_id}


@app.get("/status/{job_id}")
async def get_status(job_id: str):
    """Retrieve the status and results of an OCR job.
    
    Args:
        job_id: The unique identifier of the OCR job.
        
    Returns:
        A dictionary containing the job status, progress, and result.
        
    Raises:
        HTTPException: If the job_id is not found.
    """
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail="Job not found.")
    return jobs[job_id]


def run_ocr_job(job_id: str, pdf_path: str):
    """Internal function to execute the OCR processing pipeline.
    
    Args:
        job_id: The unique identifier of the OCR job.
        pdf_path: Path to the uploaded PDF file.
    """
    try:
        jobs[job_id]["status"] = "processing"
        
        def update_progress(current, total):
            jobs[job_id]["progress"] = current
            jobs[job_id]["total"] = total
            
        processor = BatchProcessor(progress_callback=update_progress)
        temp_dir = f"temp_{job_id}"
        
        page_texts = processor.process_pdf(pdf_path, temp_dir)
        markdown = format_text_to_markdown(page_texts)
        
        jobs[job_id]["status"] = "completed"
        jobs[job_id]["result"] = markdown
        
        # Cleanup
        os.remove(pdf_path)
        shutil.rmtree(temp_dir)
        
    except Exception as e:
        jobs[job_id]["status"] = "failed"
        jobs[job_id]["error"] = str(e)
