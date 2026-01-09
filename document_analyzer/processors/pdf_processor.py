"""
PDF document processor using PyPDF2 and pdfplumber.
"""

import os
from typing import Dict, Any
from . import BaseProcessor

try:
    import PyPDF2
    import pdfplumber
except ImportError:
    PyPDF2 = None
    pdfplumber = None


class PDFProcessor(BaseProcessor):
    """Processor for PDF documents."""

    def __init__(self):
        """Initialize PDF processor."""
        if PyPDF2 is None or pdfplumber is None:
            raise ImportError(
                "PyPDF2 and pdfplumber are required for PDF processing. "
                "Install with: pip install PyPDF2 pdfplumber"
            )

    def is_supported(self, file_path: str) -> bool:
        """Check if file is a PDF document."""
        return file_path.lower().endswith('.pdf')

    def extract_text(self, file_path: str) -> str:
        """
        Extract text from PDF document.

        Args:
            file_path: Path to PDF file

        Returns:
            Extracted text content
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        text_content = []

        # Use pdfplumber for better text extraction
        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text_content.append(page_text)
        except Exception as e:
            # Fallback to PyPDF2 if pdfplumber fails
            try:
                with open(file_path, 'rb') as file:
                    pdf_reader = PyPDF2.PdfReader(file)
                    for page in pdf_reader.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text_content.append(page_text)
            except Exception as fallback_error:
                raise Exception(
                    f"Failed to extract text from PDF: {e}. "
                    f"Fallback also failed: {fallback_error}"
                )

        return "\n\n".join(text_content)

    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """
        Extract metadata from PDF document.

        Args:
            file_path: Path to PDF file

        Returns:
            Dictionary containing PDF metadata. May include an 'error' key
            if metadata extraction fails.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        metadata = {
            'file_path': file_path,
            'file_size': os.path.getsize(file_path),
            'file_type': 'PDF'
        }

        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                metadata['num_pages'] = len(pdf_reader.pages)
                
                # Extract PDF metadata
                if pdf_reader.metadata:
                    pdf_meta = pdf_reader.metadata
                    metadata['title'] = pdf_meta.get('/Title', '')
                    metadata['author'] = pdf_meta.get('/Author', '')
                    metadata['subject'] = pdf_meta.get('/Subject', '')
                    metadata['creator'] = pdf_meta.get('/Creator', '')
                    metadata['producer'] = pdf_meta.get('/Producer', '')
                    metadata['creation_date'] = pdf_meta.get('/CreationDate', '')

        except Exception as e:
            metadata['error'] = str(e)

        return metadata
