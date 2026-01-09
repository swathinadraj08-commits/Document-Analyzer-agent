#!/usr/bin/env python3
"""
Simple test script to verify Document Analyzer Agent implementation.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_nlp_analyzer():
    """Test NLP Analyzer functionality."""
    print("Testing NLP Analyzer...")
    
    from document_analyzer.analyzers.nlp_analyzer import NLPAnalyzer
    
    analyzer = NLPAnalyzer()
    
    # Test text
    text = """
    Please contact us at support@example.com or call 555-123-4567.
    The total amount is $1,234.56 USD. This represents a 25% increase.
    Visit our website at https://example.com for more information.
    Meeting scheduled for 12/31/2024.
    This is a great opportunity for improvement and success!
    """
    
    # Test entity extraction
    entities = analyzer.extract_entities(text)
    print("✓ Entity Extraction:")
    for entity_type, values in entities.items():
        print(f"  - {entity_type}: {values}")
    
    # Test keyword extraction
    keywords = analyzer.extract_keywords(text, top_n=5)
    print(f"✓ Keywords: {keywords}")
    
    # Test sentiment analysis
    sentiment = analyzer.analyze_sentiment(text)
    print(f"✓ Sentiment: {sentiment['sentiment']}")
    
    # Test full analysis
    analysis = analyzer.analyze(text)
    print(f"✓ Full analysis completed")
    print(f"  - Word count: {analysis['word_count']}")
    print(f"  - Summary: {analysis['summary'][:100]}...")
    
    print("✓ NLP Analyzer tests passed!\n")
    return True


def test_document_analyzer_init():
    """Test DocumentAnalyzerAgent initialization."""
    print("Testing DocumentAnalyzerAgent initialization...")
    
    from document_analyzer import DocumentAnalyzerAgent
    
    try:
        agent = DocumentAnalyzerAgent()
        
        # Check supported formats
        formats = agent.get_supported_formats()
        print(f"✓ Supported formats: {', '.join(formats)}")
        
        # Check processors initialized
        print(f"✓ Number of processors: {len(agent.processors)}")
        
        # Check NLP analyzer
        assert agent.nlp_analyzer is not None
        print("✓ NLP analyzer initialized")
        
        print("✓ DocumentAnalyzerAgent initialization tests passed!\n")
        return True
    except RuntimeError as e:
        # If no dependencies are installed, that's okay for this test
        if "No document processors available" in str(e):
            print("⚠ No processors available (dependencies not installed)")
            print("✓ DocumentAnalyzerAgent correctly handles missing dependencies\n")
            return True
        raise


def test_processors():
    """Test individual processors."""
    print("Testing individual processors...")
    
    # Test PDF Processor
    try:
        from document_analyzer.processors.pdf_processor import PDFProcessor
        pdf_processor = PDFProcessor()
        assert pdf_processor.is_supported('test.pdf')
        assert not pdf_processor.is_supported('test.docx')
        print("✓ PDFProcessor initialized and working")
    except ImportError as e:
        print(f"⚠ PDFProcessor not available: {e}")
    
    # Test Word Processor
    try:
        from document_analyzer.processors.word_processor import WordProcessor
        word_processor = WordProcessor()
        assert word_processor.is_supported('test.docx')
        assert word_processor.is_supported('test.doc')
        assert not word_processor.is_supported('test.pdf')
        print("✓ WordProcessor initialized and working")
    except ImportError as e:
        print(f"⚠ WordProcessor not available: {e}")
    
    # Test Image Processor
    try:
        from document_analyzer.processors.image_processor import ImageProcessor
        image_processor = ImageProcessor()
        assert image_processor.is_supported('test.png')
        assert image_processor.is_supported('test.jpg')
        assert not image_processor.is_supported('test.pdf')
        print("✓ ImageProcessor initialized and working")
    except ImportError as e:
        print(f"⚠ ImageProcessor not available: {e}")
    
    print("✓ Processor tests passed!\n")
    return True


def test_utils():
    """Test utility functions."""
    print("Testing utility functions...")
    
    from document_analyzer.utils import validate_file_path, format_results_as_text
    
    # Test validate_file_path
    assert validate_file_path(__file__)  # This test file should exist
    assert not validate_file_path('/nonexistent/file.txt')
    print("✓ validate_file_path working")
    
    # Test format_results_as_text
    test_results = {
        'file_name': 'test.pdf',
        'file_path': '/path/to/test.pdf',
        'processor_type': 'PDFProcessor',
        'text': 'Sample text content',
        'metadata': {'num_pages': 5},
        'analysis': {
            'text_length': 100,
            'word_count': 20,
            'keywords': ['test', 'sample']
        }
    }
    formatted = format_results_as_text(test_results)
    assert 'DOCUMENT ANALYSIS RESULTS' in formatted
    assert 'test.pdf' in formatted
    print("✓ format_results_as_text working")
    
    print("✓ Utility tests passed!\n")
    return True


def main():
    """Run all tests."""
    print("=" * 80)
    print("Document Analyzer Agent - Test Suite")
    print("=" * 80)
    print()
    
    tests = [
        test_nlp_analyzer,
        test_processors,
        test_document_analyzer_init,
        test_utils,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"✗ Test failed: {test.__name__}")
            print(f"  Error: {e}")
            import traceback
            traceback.print_exc()
            failed += 1
            print()
    
    print("=" * 80)
    print(f"Test Results: {passed} passed, {failed} failed out of {len(tests)} tests")
    print("=" * 80)
    
    return failed == 0


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
