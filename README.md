# Document Analyzer Agent

An intelligent software component designed to automatically read, understand, extract, and analyze information from digital documents such as PDFs, Word files, scanned images, invoices, forms, and reports. It leverages Artificial Intelligence (AI), Natural Language Processing (NLP), and Optical Character Recognition (OCR) to convert unstructured document data into structured, actionable insights.

## Features

### Document Processing
- **PDF Documents**: Extract text and metadata from PDF files using PyPDF2 and pdfplumber
- **Word Documents**: Process .docx and .doc files with python-docx
- **Images**: OCR capabilities for scanned documents and images (PNG, JPG, TIFF, BMP, GIF)

### Natural Language Processing
- **Entity Extraction**: Automatically identify emails, phone numbers, dates, URLs, currency amounts, and percentages
- **Keyword Extraction**: Extract the most important keywords from documents
- **Text Summarization**: Generate concise summaries of long documents
- **Sentiment Analysis**: Analyze the overall sentiment (positive, negative, neutral) of document content

### Intelligence & Analysis
- **Metadata Extraction**: Retrieve document properties, author info, creation dates, and more
- **Structured Data Conversion**: Transform unstructured documents into structured JSON data
- **Batch Processing**: Analyze multiple documents efficiently in one operation

## Installation

### Prerequisites
- Python 3.7 or higher
- Tesseract OCR (for image processing)

### Install Tesseract OCR

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

**macOS:**
```bash
brew install tesseract
```

**Windows:**
Download and install from: https://github.com/UB-Mannheim/tesseract/wiki

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Optional: Advanced NLP Libraries

For enhanced analysis capabilities with advanced AI models:

```bash
pip install -r requirements-optional.txt
```

Note: The optional requirements include heavyweight libraries (spaCy, transformers, torch) that are not required for basic functionality.

## Quick Start

### Basic Usage

```python
from document_analyzer import DocumentAnalyzerAgent

# Initialize the agent
agent = DocumentAnalyzerAgent()

# Analyze a document
results = agent.analyze_document('invoice.pdf')

# Print extracted text
print(results['text'])

# Print extracted entities
print(results['analysis']['entities'])

# Print summary
print(results['analysis']['summary'])
```

### Command Line Example

```bash
# Analyze a single document
python examples/example_usage.py path/to/document.pdf

# Batch process multiple documents
python examples/batch_processing.py documents/

# Process files matching a pattern
python examples/batch_processing.py 'invoices/*.pdf'
```

## Usage Examples

### Analyze a PDF Document

```python
from document_analyzer import DocumentAnalyzerAgent

agent = DocumentAnalyzerAgent()

# Full analysis with metadata and NLP
results = agent.analyze_document(
    'report.pdf',
    extract_metadata=True,
    perform_nlp=True
)

# Access different parts of the analysis
print(f"Document: {results['file_name']}")
print(f"Pages: {results['metadata']['num_pages']}")
print(f"Keywords: {results['analysis']['keywords']}")
print(f"Sentiment: {results['analysis']['sentiment']['sentiment']}")
```

### Extract Structured Data

```python
from document_analyzer import DocumentAnalyzerAgent

agent = DocumentAnalyzerAgent()

# Extract structured data from unstructured document
structured_data = agent.extract_structured_data('invoice.pdf')

# Access structured information
print(structured_data['entities'])  # Emails, phone numbers, dates, etc.
print(structured_data['keywords'])  # Key terms
print(structured_data['summary'])   # Document summary
```

### Process Images with OCR

```python
from document_analyzer import DocumentAnalyzerAgent

agent = DocumentAnalyzerAgent()

# Analyze scanned document or image
results = agent.analyze_document('scanned_form.png')

# OCR-extracted text
print(results['text'])

# Extracted information
entities = results['analysis']['entities']
print(f"Found emails: {entities.get('email', [])}")
print(f"Found dates: {entities.get('date', [])}")
```

### Batch Processing

```python
from document_analyzer import DocumentAnalyzerAgent

agent = DocumentAnalyzerAgent()

# Process multiple documents
file_paths = ['doc1.pdf', 'doc2.docx', 'scan1.png']
results = agent.batch_analyze(file_paths)

# Process results
for result in results:
    if 'error' not in result:
        print(f"✓ {result['file_name']}")
        print(f"  Summary: {result['analysis']['summary']}")
    else:
        print(f"✗ {result['file_path']}: {result['error']}")
```

### Save Results to File

```python
from document_analyzer import DocumentAnalyzerAgent
from document_analyzer.utils import save_results_to_file

agent = DocumentAnalyzerAgent()
results = agent.analyze_document('document.pdf')

# Save as JSON
save_results_to_file(results, 'output/analysis.json', format='json')

# Save as formatted text
save_results_to_file(results, 'output/analysis.txt', format='txt')
```

## Project Structure

```
Document-Analyzer-agent/
├── document_analyzer/
│   ├── __init__.py              # Package initialization
│   ├── agent.py                 # Main DocumentAnalyzerAgent class
│   ├── processors/              # Document processors
│   │   ├── __init__.py
│   │   ├── base_processor.py   # Base processor interface
│   │   ├── pdf_processor.py    # PDF document processor
│   │   ├── word_processor.py   # Word document processor
│   │   └── image_processor.py  # Image/OCR processor
│   ├── analyzers/               # NLP analyzers
│   │   ├── __init__.py
│   │   └── nlp_analyzer.py     # NLP analysis module
│   └── utils/                   # Utility functions
│       └── __init__.py
├── examples/
│   ├── example_usage.py         # Basic usage example
│   └── batch_processing.py      # Batch processing example
├── tests/                       # Test files
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## API Reference

### DocumentAnalyzerAgent

Main class for document analysis.

#### Methods

- `analyze_document(file_path, extract_metadata=True, perform_nlp=True)`: Analyze a single document
- `batch_analyze(file_paths, extract_metadata=True, perform_nlp=True)`: Analyze multiple documents
- `extract_structured_data(file_path)`: Extract structured data from unstructured document
- `get_supported_formats()`: Get list of supported file formats

### Processors

#### PDFProcessor
- `extract_text(file_path)`: Extract text from PDF
- `extract_metadata(file_path)`: Extract PDF metadata
- `is_supported(file_path)`: Check if file is PDF

#### WordProcessor
- `extract_text(file_path)`: Extract text from Word document
- `extract_metadata(file_path)`: Extract Word document metadata
- `is_supported(file_path)`: Check if file is Word document

#### ImageProcessor
- `extract_text(file_path)`: Extract text from image using OCR
- `extract_metadata(file_path)`: Extract image metadata
- `is_supported(file_path)`: Check if file is supported image format

### NLPAnalyzer

Natural Language Processing analyzer.

#### Methods

- `extract_entities(text)`: Extract entities (emails, phones, dates, URLs, etc.)
- `extract_keywords(text, top_n=10)`: Extract top keywords
- `summarize_text(text, num_sentences=3)`: Generate text summary
- `analyze_sentiment(text)`: Perform sentiment analysis
- `analyze(text)`: Perform comprehensive text analysis

## Supported Document Types

- **PDF**: .pdf
- **Word**: .docx, .doc
- **Images**: .png, .jpg, .jpeg, .tiff, .bmp, .gif

## Output Format

The agent returns a dictionary with the following structure:

```python
{
    'file_path': 'path/to/document.pdf',
    'file_name': 'document.pdf',
    'processor_type': 'PDFProcessor',
    'text': 'Extracted text content...',
    'metadata': {
        'num_pages': 5,
        'title': 'Document Title',
        'author': 'John Doe',
        # ... more metadata
    },
    'analysis': {
        'text_length': 1234,
        'word_count': 250,
        'entities': {
            'email': ['example@email.com'],
            'phone': ['555-1234'],
            'date': ['01/01/2024'],
            # ... more entities
        },
        'keywords': ['keyword1', 'keyword2', ...],
        'summary': 'Document summary...',
        'sentiment': {
            'sentiment': 'positive',
            'positive_count': 5,
            'negative_count': 1,
            'confidence': 0.15
        }
    }
}
```

## Requirements

See `requirements.txt` for full list of dependencies:
- PyPDF2 - PDF processing
- python-docx - Word document processing
- Pillow - Image handling
- pytesseract - OCR functionality
- pdfplumber - Advanced PDF text extraction

## License

This project is open source and available for educational and commercial use.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## Support

For issues and questions, please open an issue on the GitHub repository.

## Future Enhancements

Potential future features:
- Advanced AI models (transformers) for better NLP
- Support for more document formats (Excel, PowerPoint, etc.)
- Form field extraction for invoices and structured documents
- Multi-language support
- Cloud storage integration
- REST API server mode
- GUI application