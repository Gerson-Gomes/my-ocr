import pytest
from app.markdown_formatter import format_text_to_markdown

def test_format_text_to_markdown_success():
    pages = ["Page 1 text", "Page 2 text"]
    markdown = format_text_to_markdown(pages)
    
    assert "Page 1 text" in markdown
    assert "Page 2 text" in markdown
    assert "---" in markdown  # Page separator

def test_format_text_to_markdown_no_page_numbers():
    pages = ["Page 1 text", "Page 2 text"]
    markdown = format_text_to_markdown(pages, include_page_numbers=False)
    
    assert "Page 1 text" in markdown
    assert "Page 2 text" in markdown
    assert "## Page 1" not in markdown

def test_format_text_to_markdown_cleaning():
    pages = ["Page 1\n\n\ntext", "Page 2 text"]
    markdown = format_text_to_markdown(pages)
    
    assert "\n\n\n" not in markdown
    assert "Page 1\n\ntext" in markdown

def test_format_text_to_markdown_empty():
    assert format_text_to_markdown([]) == ""
