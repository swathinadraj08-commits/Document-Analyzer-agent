"""
Base processor interface for document processing.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseProcessor(ABC):
    """Abstract base class for document processors."""

    @abstractmethod
    def extract_text(self, file_path: str) -> str:
        """
        Extract text content from a document.

        Args:
            file_path: Path to the document file

        Returns:
            Extracted text content as a string
        """
        pass

    @abstractmethod
    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """
        Extract metadata from a document.

        Args:
            file_path: Path to the document file

        Returns:
            Dictionary containing document metadata
        """
        pass

    @abstractmethod
    def is_supported(self, file_path: str) -> bool:
        """
        Check if the file type is supported by this processor.

        Args:
            file_path: Path to the document file

        Returns:
            True if file type is supported, False otherwise
        """
        pass


__all__ = ["BaseProcessor"]

