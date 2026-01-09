#!/usr/bin/env python3
"""
Example script demonstrating basic usage of Document Analyzer Agent.
"""

import sys
import os

# Add parent directory to path to import document_analyzer
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from document_analyzer import DocumentAnalyzerAgent
from document_analyzer.utils import save_results_to_file, format_results_as_text


def main():
    """Main example function."""
    print("=" * 80)
    print("Document Analyzer Agent - Example Usage")
    print("=" * 80)
    print()

    # Initialize the agent
    print("Initializing Document Analyzer Agent...")
    agent = DocumentAnalyzerAgent()
    
    # Show supported formats
    print(f"Supported formats: {', '.join(agent.get_supported_formats())}")
    print()

    # Check if example file path is provided
    if len(sys.argv) < 2:
        print("Usage: python example_usage.py <path_to_document>")
        print()
        print("Example:")
        print("  python example_usage.py sample.pdf")
        print("  python example_usage.py invoice.docx")
        print("  python example_usage.py scanned_document.png")
        return

    file_path = sys.argv[1]

    # Validate file exists
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        return

    print(f"Analyzing document: {file_path}")
    print()

    try:
        # Analyze the document
        results = agent.analyze_document(
            file_path,
            extract_metadata=True,
            perform_nlp=True
        )

        # Display results
        print(format_results_as_text(results))

        # Save results to JSON file
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)
        
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        json_output = os.path.join(output_dir, f"{base_name}_analysis.json")
        txt_output = os.path.join(output_dir, f"{base_name}_analysis.txt")

        save_results_to_file(results, json_output, format='json')
        save_results_to_file(results, txt_output, format='txt')

        print(f"\nResults saved to:")
        print(f"  - {json_output}")
        print(f"  - {txt_output}")

    except Exception as e:
        print(f"Error analyzing document: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
