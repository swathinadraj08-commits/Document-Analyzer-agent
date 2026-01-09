#!/usr/bin/env python3
"""
Example script for batch processing multiple documents.
"""

import sys
import os
import glob

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from document_analyzer import DocumentAnalyzerAgent
from document_analyzer.utils import save_results_to_file


def main():
    """Main batch processing function."""
    print("=" * 80)
    print("Document Analyzer Agent - Batch Processing Example")
    print("=" * 80)
    print()

    if len(sys.argv) < 2:
        print("Usage: python batch_processing.py <directory_or_pattern>")
        print()
        print("Examples:")
        print("  python batch_processing.py documents/")
        print("  python batch_processing.py 'invoices/*.pdf'")
        print("  python batch_processing.py '*.docx'")
        return

    pattern = sys.argv[1]

    # Get list of files
    if os.path.isdir(pattern):
        # Get all supported files in directory
        file_paths = []
        for ext in ['.pdf', '.docx', '.doc', '.png', '.jpg', '.jpeg']:
            file_paths.extend(glob.glob(os.path.join(pattern, f'*{ext}')))
    else:
        # Use glob pattern
        file_paths = glob.glob(pattern)

    if not file_paths:
        print(f"No files found matching: {pattern}")
        return

    print(f"Found {len(file_paths)} file(s) to process")
    print()

    # Initialize agent
    agent = DocumentAnalyzerAgent()

    # Process files
    print("Processing documents...")
    results = agent.batch_analyze(file_paths)

    # Display summary
    print()
    print("=" * 80)
    print("BATCH PROCESSING SUMMARY")
    print("=" * 80)
    
    successful = sum(1 for r in results if 'error' not in r)
    failed = len(results) - successful

    print(f"Total files: {len(results)}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print()

    # Save individual results
    output_dir = "output/batch"
    os.makedirs(output_dir, exist_ok=True)

    for result in results:
        if 'error' not in result:
            base_name = os.path.splitext(os.path.basename(result['file_path']))[0]
            output_file = os.path.join(output_dir, f"{base_name}_analysis.json")
            save_results_to_file(result, output_file, format='json')
            print(f"✓ {result['file_name']}")
        else:
            print(f"✗ {os.path.basename(result['file_path'])}: {result['error']}")

    # Save batch summary
    batch_summary = os.path.join(output_dir, "batch_summary.json")
    save_results_to_file({
        'total_files': len(results),
        'successful': successful,
        'failed': failed,
        'results': results
    }, batch_summary, format='json')

    print()
    print(f"Batch summary saved to: {batch_summary}")


if __name__ == "__main__":
    main()
