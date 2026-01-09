"""Response formatting utilities."""

import json
from typing import Any, Dict


def format_success_response(data: Any, message: str = "Success") -> Dict:
    """Format successful API response."""
    return {
        "status": "success",
        "message": message,
        "data": data
    }


def format_error_response(error: str, details: str = None) -> Dict:
    """Format error API response."""
    response = {
        "status": "error",
        "error": error
    }
    if details:
        response["details"] = details
    return response


def format_summary_response(summaries: Dict[str, str]) -> Dict:
    """Format summary response."""
    return format_success_response({
        "summaries": summaries
    }, "Summaries generated successfully")


def format_insights_response(insights: str) -> Dict:
    """Format insights response."""
    return format_success_response({
        "insights": insights
    }, "Insights extracted successfully")


def format_qa_response(question: str, answer: str) -> Dict:
    """Format Q&A response."""
    return format_success_response({
        "question": question,
        "answer": answer
    }, "Question answered successfully")


def format_upload_response(session_id: str, file_name: str, text_length: int) -> Dict:
    """Format file upload response."""
    return format_success_response({
        "session_id": session_id,
        "file_name": file_name,
        "text_length": text_length
    }, "Document uploaded successfully")


def format_json(data: Any) -> str:
    """Format data as JSON string."""
    return json.dumps(data, indent=2)
