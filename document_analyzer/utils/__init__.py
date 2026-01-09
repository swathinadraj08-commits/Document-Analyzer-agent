"""
Utility functions for the Document Analyzer Agent.
"""

import os
import json
from typing import Dict, Any


def save_results_to_file(results: Dict[str, Any], output_path: str, format: str = 'json'):
    """
    Save analysis results to a file.

    Args:
        results: Analysis results dictionary
        output_path: Path to save the results
        format: Output format ('json' or 'txt')
    """
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else '.', exist_ok=True)

    if format == 'json':
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
    elif format == 'txt':
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(format_results_as_text(results))
    else:
        raise ValueError(f"Unsupported format: {format}")


def format_results_as_text(results: Dict[str, Any]) -> str:
    """
    Format analysis results as human-readable text.

    Args:
        results: Analysis results dictionary

    Returns:
        Formatted text string
    """
    lines = []
    lines.append("=" * 80)
    lines.append("DOCUMENT ANALYSIS RESULTS")
    lines.append("=" * 80)
    lines.append("")

    # Document info
    lines.append(f"File: {results.get('file_name', 'N/A')}")
    lines.append(f"Path: {results.get('file_path', 'N/A')}")
    lines.append(f"Processor: {results.get('processor_type', 'N/A')}")
    lines.append("")

    # Metadata
    if 'metadata' in results:
        lines.append("METADATA:")
        lines.append("-" * 40)
        for key, value in results['metadata'].items():
            if key not in ['file_path']:
                lines.append(f"  {key}: {value}")
        lines.append("")

    # Analysis results
    if 'analysis' in results:
        analysis = results['analysis']
        
        lines.append("ANALYSIS:")
        lines.append("-" * 40)
        lines.append(f"  Text Length: {analysis.get('text_length', 0)} characters")
        lines.append(f"  Word Count: {analysis.get('word_count', 0)} words")
        lines.append("")

        # Entities
        if 'entities' in analysis and analysis['entities']:
            lines.append("  Extracted Entities:")
            for entity_type, values in analysis['entities'].items():
                lines.append(f"    {entity_type.capitalize()}: {', '.join(values)}")
            lines.append("")

        # Keywords
        if 'keywords' in analysis and analysis['keywords']:
            lines.append(f"  Keywords: {', '.join(analysis['keywords'])}")
            lines.append("")

        # Summary
        if 'summary' in analysis:
            lines.append("  Summary:")
            lines.append(f"    {analysis['summary']}")
            lines.append("")

        # Sentiment
        if 'sentiment' in analysis:
            sentiment = analysis['sentiment']
            lines.append("  Sentiment Analysis:")
            lines.append(f"    Overall: {sentiment.get('sentiment', 'N/A')}")
            lines.append(f"    Positive words: {sentiment.get('positive_count', 0)}")
            lines.append(f"    Negative words: {sentiment.get('negative_count', 0)}")
            lines.append(f"    Confidence: {sentiment.get('confidence', 0):.2f}")
            lines.append("")

    # Extracted text (truncated)
    if 'text' in results and results['text']:
        lines.append("EXTRACTED TEXT (first 500 characters):")
        lines.append("-" * 40)
        text_preview = results['text'][:500]
        if len(results['text']) > 500:
            text_preview += "..."
        lines.append(text_preview)
        lines.append("")

    lines.append("=" * 80)
    return "\n".join(lines)


def validate_file_path(file_path: str) -> bool:
    """
    Validate that a file path exists and is a file.

    Args:
        file_path: Path to validate

    Returns:
        True if valid, False otherwise
    """
    return os.path.exists(file_path) and os.path.isfile(file_path)
