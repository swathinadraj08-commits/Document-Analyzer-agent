"""Text cleaning and normalization module."""

import re


def clean_text(text):
    """
    Clean and normalize text.
    
    Args:
        text: Raw text to clean
    
    Returns:
        Cleaned text
    """
    # Remove excessive whitespace
    text = re.sub(r'\n\n+', '\n', text)
    
    # Remove leading/trailing whitespace from each line
    lines = [line.strip() for line in text.split('\n')]
    text = '\n'.join(lines)
    
    # Remove extra spaces between words
    text = re.sub(r' +', ' ', text)
    
    # Remove special control characters but keep common ones
    text = ''.join(char if ord(char) >= 32 or char in '\n\t' else '' for char in text)
    
    # Remove repeated punctuation
    text = re.sub(r'([.!?]){2,}', r'\1', text)
    
    # Normalize quotes
    text = text.replace('"', '"').replace('"', '"')
    text = text.replace(''', "'").replace(''', "'")
    
    return text.strip()


def remove_headers_footers(text, threshold=0.8):
    """
    Attempt to remove repeated headers/footers.
    
    Args:
        text: Text to process
        threshold: Similarity threshold for detecting repeated content
    
    Returns:
        Text with probable headers/footers removed
    """
    lines = text.split('\n')
    
    if len(lines) < 10:
        return text
    
    # Track line frequency at start/end
    line_counts = {}
    for line in lines[:5] + lines[-5:]:
        if line.strip() and len(line.strip()) > 5:
            line_counts[line] = line_counts.get(line, 0) + 1
    
    # Filter out highly repeated lines
    filtered_lines = [line for line in lines if line_counts.get(line, 0) < 2]
    
    return '\n'.join(filtered_lines)


def normalize_encoding(text):
    """
    Normalize text encoding issues.
    
    Args:
        text: Text potentially with encoding issues
    
    Returns:
        Normalized text
    """
    # Replace common encoding issues
    replacements = {
        'â€™': "'",
        'â€œ': '"',
        'â€\x9d': '"',
        'â€"': '-',
        'â€"': '–',
    }
    
    for old, new in replacements.items():
        text = text.replace(old, new)
    
    return text


def extract_sentences(text):
    """
    Extract sentences from text.
    
    Args:
        text: Text to process
    
    Returns:
        List of sentences
    """
    # Simple sentence splitting
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return [s.strip() for s in sentences if s.strip()]
