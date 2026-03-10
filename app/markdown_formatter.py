from typing import List


def format_text_to_markdown(pages: List[str], include_page_numbers: bool = True) -> str:
    """Format a list of extracted text pages into a single Markdown document.
    
    Args:
        pages: List of text strings from each page.
        include_page_numbers: Whether to add page number headers.
        
    Returns:
        Formatted Markdown string.
    """
    if not pages:
        return ""
    
    markdown_pages = []
    for i, page_text in enumerate(pages):
        clean_text = page_text.strip()
        # Remove more than 2 consecutive newlines
        while "\n\n\n" in clean_text:
            clean_text = clean_text.replace("\n\n\n", "\n\n")
            
        page_content = ""
        if include_page_numbers:
            page_content += f"## Page {i+1}\n\n"
        
        page_content += clean_text
        markdown_pages.append(page_content)
    
    # Join pages with a horizontal rule separator
    return "\n\n---\n\n".join(markdown_pages)
