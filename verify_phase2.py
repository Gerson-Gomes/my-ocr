from app.batch_processor import BatchProcessor
from app.markdown_formatter import format_text_to_markdown
import os

def verify():
    pdf_path = "tests/sample.pdf"
    temp_dir = "temp_verification"
    output_path = "output.md"
    
    print(f"Starting batch processing for {pdf_path}...")
    
    def progress(current, total):
        print(f"Progress: {current}/{total}")
        
    processor = BatchProcessor(progress_callback=progress)
    page_texts = processor.process_pdf(pdf_path, temp_dir)
    
    print("Formatting to Markdown...")
    markdown = format_text_to_markdown(page_texts)
    
    with open(output_path, "w") as f:
        f.write(markdown)
        
    print("-" * 20)
    print(f"Markdown saved to {output_path}")
    print("Preview of output.md:")
    print(markdown[:200] + "...")
    print("-" * 20)
    
    if "Page 1" in markdown and "Page 2" in markdown and "---" in markdown:
        print("SUCCESS: PDF and Batch processing working correctly.")
    else:
        print("FAILURE: Output not as expected.")

if __name__ == "__main__":
    verify()
