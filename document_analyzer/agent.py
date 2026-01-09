"""
Document Analyzer Agent - Main orchestrator class.
"""

import os
import logging
from typing import Dict, Any, Optional, List
from .processors.pdf_processor import PDFProcessor
from .processors.word_processor import WordProcessor
from .processors.image_processor import ImageProcessor
from .processors import BaseProcessor
from .analyzers.nlp_analyzer import NLPAnalyzer

# Set up logging
logger = logging.getLogger(__name__)


class DocumentAnalyzerAgent:
    """
    Main Document Analyzer Agent that orchestrates document processing and analysis.
    
    This intelligent agent automatically reads, understands, extracts, and analyzes
    information from various document types including PDFs, Word files, and images.
    """

    def __init__(self):
        """Initialize the Document Analyzer Agent."""
        self.processors: List[BaseProcessor] = []
        self.nlp_analyzer = NLPAnalyzer()
        self._initialize_processors()

    def _initialize_processors(self):
        """Initialize all available document processors."""
        try:
            self.processors.append(PDFProcessor())
        except ImportError:
            logger.warning("PDF processor not available. Install PyPDF2 and pdfplumber.")

        try:
            self.processors.append(WordProcessor())
        except ImportError:
            logger.warning("Word processor not available. Install python-docx.")

        try:
            self.processors.append(ImageProcessor())
        except ImportError:
            logger.warning("Image processor not available. Install Pillow and pytesseract.")

        if not self.processors:
            raise RuntimeError(
                "No document processors available. "
                "Please install required dependencies from requirements.txt"
            )

    def _get_processor(self, file_path: str) -> Optional[BaseProcessor]:
        """
        Get appropriate processor for the given file.

        Args:
            file_path: Path to the document file

        Returns:
            Appropriate processor or None if file type not supported
        """
        for processor in self.processors:
            if processor.is_supported(file_path):
                return processor
        return None

    def analyze_document(self, file_path: str, extract_metadata: bool = True,
                        perform_nlp: bool = True) -> Dict[str, Any]:
        """
        Analyze a document and extract information.

        Args:
            file_path: Path to the document file
            extract_metadata: Whether to extract document metadata
            perform_nlp: Whether to perform NLP analysis on extracted text

        Returns:
            Dictionary containing all extracted information and analysis results

        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If file type is not supported
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        # Get appropriate processor
        processor = self._get_processor(file_path)
        if not processor:
            raise ValueError(
                f"Unsupported file type: {file_path}. "
                f"Supported types: PDF, DOCX, images (PNG, JPG, etc.)"
            )

        # Extract text
        text = processor.extract_text(file_path)

        # Build result dictionary
        result = {
            'file_path': file_path,
            'file_name': os.path.basename(file_path),
            'processor_type': processor.__class__.__name__,
            'text': text
        }

        # Extract metadata if requested
        if extract_metadata:
            result['metadata'] = processor.extract_metadata(file_path)

        # Perform NLP analysis if requested
        if perform_nlp and text:
            result['analysis'] = self.nlp_analyzer.analyze(text)

        return result

    def batch_analyze(self, file_paths: List[str], extract_metadata: bool = True,
                     perform_nlp: bool = True) -> List[Dict[str, Any]]:
        """
        Analyze multiple documents.

        Args:
            file_paths: List of paths to document files
            extract_metadata: Whether to extract document metadata
            perform_nlp: Whether to perform NLP analysis on extracted text

        Returns:
            List of dictionaries containing analysis results for each document
        """
        results = []
        for file_path in file_paths:
            try:
                result = self.analyze_document(
                    file_path,
                    extract_metadata=extract_metadata,
                    perform_nlp=perform_nlp
                )
                results.append(result)
            except Exception as e:
                results.append({
                    'file_path': file_path,
                    'error': str(e)
                })
        return results

    def extract_structured_data(self, file_path: str) -> Dict[str, Any]:
        """
        Extract structured data from unstructured document.

        Args:
            file_path: Path to the document file

        Returns:
            Dictionary containing structured data extracted from document
        """
        result = self.analyze_document(file_path, extract_metadata=True, perform_nlp=True)
        
        # Create structured output
        structured_data = {
            'document_info': {
                'name': result.get('file_name'),
                'path': result.get('file_path'),
                'type': result.get('processor_type')
            }
        }

        # Add metadata
        if 'metadata' in result:
            structured_data['metadata'] = result['metadata']

        # Add extracted entities
        if 'analysis' in result and 'entities' in result['analysis']:
            structured_data['entities'] = result['analysis']['entities']

        # Add keywords
        if 'analysis' in result and 'keywords' in result['analysis']:
            structured_data['keywords'] = result['analysis']['keywords']

        # Add summary
        if 'analysis' in result and 'summary' in result['analysis']:
            structured_data['summary'] = result['analysis']['summary']

        # Add sentiment
        if 'analysis' in result and 'sentiment' in result['analysis']:
            structured_data['sentiment'] = result['analysis']['sentiment']

        return structured_data

    def get_supported_formats(self) -> List[str]:
        """
        Get list of supported file formats.

        Returns:
            List of supported file extensions
        """
        formats = []
        for processor in self.processors:
            processor_name = processor.__class__.__name__
            if 'PDF' in processor_name:
                formats.append('.pdf')
            elif 'Word' in processor_name:
                formats.extend(['.docx', '.doc'])
            elif 'Image' in processor_name:
                formats.extend(['.png', '.jpg', '.jpeg', '.tiff', '.bmp', '.gif'])
        return formats
