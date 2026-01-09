"""Text chunking module for context window management."""


def chunk_text(text, size=900, overlap=150):
    """
    Split text into overlapping chunks for efficient processing.
    
    Args:
        text: Text to chunk
        size: Size of each chunk in characters
        overlap: Overlap between chunks in characters
    
    Returns:
        List of text chunks
    """
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    
    if overlap >= size:
        raise ValueError("Overlap cannot be >= chunk size")
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = min(start + size, len(text))
        chunk = text[start:end]
        
        if chunk.strip():  # Only add non-empty chunks
            chunks.append(chunk)
        
        if end >= len(text):
            break
        
        start += size - overlap
    
    return chunks


def chunk_by_sentences(text, sentences_per_chunk=10, max_chars=900):
    """
    Chunk text by sentences with size constraints.
    
    Args:
        text: Text to chunk
        sentences_per_chunk: Target number of sentences per chunk
        max_chars: Maximum characters per chunk
    
    Returns:
        List of text chunks
    """
    import re
    
    # Split into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    chunks = []
    current_chunk = []
    current_length = 0
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        
        # Check if adding this sentence would exceed limits
        potential_length = current_length + len(sentence) + 1
        potential_count = len(current_chunk) + 1
        
        if (potential_length > max_chars or potential_count > sentences_per_chunk) and current_chunk:
            # Save current chunk
            chunks.append(' '.join(current_chunk))
            current_chunk = [sentence]
            current_length = len(sentence)
        else:
            current_chunk.append(sentence)
            current_length = potential_length
    
    # Add remaining chunk
    if current_chunk:
        chunks.append(' '.join(current_chunk))
    
    return chunks


def smart_chunk(text, min_size=500, max_size=1000):
    """
    Chunk text intelligently by paragraphs and sentences.
    
    Args:
        text: Text to chunk
        min_size: Minimum chunk size
        max_size: Maximum chunk size
    
    Returns:
        List of text chunks
    """
    paragraphs = text.split('\n\n')
    chunks = []
    current_chunk = []
    current_size = 0
    
    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        
        para_size = len(para)
        
        # If paragraph alone exceeds max, chunk it
        if para_size > max_size:
            if current_chunk:
                chunks.append('\n\n'.join(current_chunk))
                current_chunk = []
                current_size = 0
            
            # Recursively chunk large paragraph
            sub_chunks = chunk_text(para, size=max_size, overlap=100)
            chunks.extend(sub_chunks)
        else:
            # Try to add paragraph to current chunk
            potential_size = current_size + para_size + 2  # +2 for \n\n
            
            if potential_size > max_size and current_chunk:
                if current_size >= min_size:
                    chunks.append('\n\n'.join(current_chunk))
                    current_chunk = [para]
                    current_size = para_size
                else:
                    current_chunk.append(para)
                    current_size = potential_size
            else:
                current_chunk.append(para)
                current_size = potential_size
    
    # Add remaining chunk
    if current_chunk:
        chunks.append('\n\n'.join(current_chunk))
    
    return chunks
