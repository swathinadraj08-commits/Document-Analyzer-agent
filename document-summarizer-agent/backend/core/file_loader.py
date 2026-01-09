"""File extraction module for PDF, DOCX, and TXT files."""

import os
from pathlib import Path


def extract_text(file_path, file_type):
    """
    Extract text from different file types.
    
    Args:
        file_path: Path to the file
        file_type: Type of file (pdf, docx, txt)
    
    Returns:
        Extracted text as string
    """
    file_type = file_type.lower()
    
    if file_type == "pdf":
        return extract_pdf(file_path)
    elif file_type == "docx":
        return extract_docx(file_path)
    elif file_type == "txt":
        return extract_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_type}")


def extract_pdf(file_path):
    """Extract text from PDF file."""
    try:
        import PyPDF2
        text = []
        with open(file_path, "rb") as pdf_file:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            for page in pdf_reader.pages:
                text.append(page.extract_text())
        return "\n".join(text)
    except ImportError:
        raise ImportError("PyPDF2 is required for PDF extraction. Install with: pip install PyPDF2")


def extract_docx(file_path):
    """Extract text from DOCX file."""
    try:
        from docx import Document
        doc = Document(file_path)
        text = []
        for para in doc.paragraphs:
            text.append(para.text)
        return "\n".join(text)
    except ImportError:
        raise ImportError("python-docx is required for DOCX extraction. Install with: pip install python-docx")


def extract_txt(file_path):
    """Extract text from TXT file."""
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def validate_file(file_path, allowed_types):
    """
    Validate if file exists and is of allowed type.
    
    Args:
        file_path: Path to the file
        allowed_types: Set of allowed file extensions
    
    Returns:
        Tuple (is_valid, error_message)
    """
    if not os.path.exists(file_path):
        return False, "File does not exist"
    
    file_ext = Path(file_path).suffix.lstrip(".").lower()
    
    if file_ext not in allowed_types:
        return False, f"File type .{file_ext} is not supported"
    
    if os.path.getsize(file_path) == 0:
        return False, "File is empty"
    
    return True, None
