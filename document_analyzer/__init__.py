"""
Document Analyzer Agent

An intelligent software component designed to automatically read, understand, 
extract, and analyze information from digital documents.
"""

__version__ = "1.0.0"
__author__ = "Document Analyzer Team"

from .agent import DocumentAnalyzerAgent
from .processors.pdf_processor import PDFProcessor
from .processors.word_processor import WordProcessor
from .processors.image_processor import ImageProcessor
from .analyzers.nlp_analyzer import NLPAnalyzer

__all__ = [
    "DocumentAnalyzerAgent",
    "PDFProcessor",
    "WordProcessor",
    "ImageProcessor",
    "NLPAnalyzer",
]
