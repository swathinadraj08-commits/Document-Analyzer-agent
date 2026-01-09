"""
Word document processor using python-docx.
"""

import os
from typing import Dict, Any
from . import BaseProcessor

try:
    import docx
except ImportError:
    docx = None


class WordProcessor(BaseProcessor):
    """Processor for Word documents (.docx)."""

    def __init__(self):
        """Initialize Word processor."""
        if docx is None:
            raise ImportError(
                "python-docx is required for Word document processing. "
                "Install with: pip install python-docx"
            )

    def is_supported(self, file_path: str) -> bool:
        """Check if file is a Word document."""
        return file_path.lower().endswith(('.docx', '.doc'))

    def extract_text(self, file_path: str) -> str:
        """
        Extract text from Word document.

        Args:
            file_path: Path to Word file

        Returns:
            Extracted text content
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        try:
            doc = docx.Document(file_path)
            text_content = []

            # Extract text from paragraphs
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text_content.append(paragraph.text)

            # Extract text from tables
            for table in doc.tables:
                for row in table.rows:
                    row_text = []
                    for cell in row.cells:
                        if cell.text.strip():
                            row_text.append(cell.text)
                    if row_text:
                        text_content.append(" | ".join(row_text))

            return "\n".join(text_content)

        except Exception as e:
            raise Exception(f"Failed to extract text from Word document: {e}")

    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """
        Extract metadata from Word document.

        Args:
            file_path: Path to Word file

        Returns:
            Dictionary containing Word document metadata. May include an 'error'
            key if metadata extraction fails.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        metadata = {
            'file_path': file_path,
            'file_size': os.path.getsize(file_path),
            'file_type': 'Word Document'
        }

        try:
            doc = docx.Document(file_path)
            
            # Count elements
            metadata['num_paragraphs'] = len(doc.paragraphs)
            metadata['num_tables'] = len(doc.tables)
            metadata['num_sections'] = len(doc.sections)

            # Extract core properties
            if doc.core_properties:
                core_props = doc.core_properties
                metadata['title'] = core_props.title or ''
                metadata['author'] = core_props.author or ''
                metadata['subject'] = core_props.subject or ''
                metadata['created'] = str(core_props.created) if core_props.created else ''
                metadata['modified'] = str(core_props.modified) if core_props.modified else ''

        except Exception as e:
            metadata['error'] = str(e)

        return metadata
