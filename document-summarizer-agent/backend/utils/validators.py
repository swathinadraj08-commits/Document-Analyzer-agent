"""Validation utilities."""

import os
from pathlib import Path


def validate_api_key(api_key: str) -> bool:
    """Validate API key format."""
    return api_key and len(api_key) > 10


def validate_file_extension(filename: str, allowed: set) -> bool:
    """Check if file extension is allowed."""
    ext = Path(filename).suffix.lstrip(".").lower()
    return ext in allowed


def validate_session_id(session_id: str) -> bool:
    """Validate session ID format."""
    # UUID format validation
    if len(session_id) != 36:
        return False
    parts = session_id.split("-")
    return len(parts) == 5


def validate_chunk_size(size: int, overlap: int) -> tuple:
    """
    Validate chunk parameters.
    
    Returns:
        Tuple (is_valid, error_message)
    """
    if size <= 0:
        return False, "Chunk size must be positive"
    if overlap >= size:
        return False, "Overlap cannot be >= chunk size"
    return True, None


def sanitize_filename(filename: str) -> str:
    """Remove potentially dangerous characters from filename."""
    forbidden = r'<>:"/\|?*'
    for char in forbidden:
        filename = filename.replace(char, "_")
    return filename


def get_file_size_mb(file_path: str) -> float:
    """Get file size in MB."""
    return os.path.getsize(file_path) / (1024 * 1024)
