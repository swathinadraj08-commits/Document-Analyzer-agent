"""Main Flask API server for Document Summarizer Agent."""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import tempfile

from config import (
    OPENROUTER_API_KEY, OPENROUTER_MODEL, ALLOWED_EXTENSIONS, MAX_FILE_SIZE,
    CHUNK_SIZE, CHUNK_OVERLAP, DEBUG, PORT, HOST
)

from core.file_loader import extract_text, validate_file
from core.text_cleaner import clean_text
from core.chunker import smart_chunk
from core.memory_store import memory_store
from core.summarizer import summarizer
from core.insights import insight_extractor
from core.qa_engine import qa_engine

from utils.validators import (
    validate_api_key, validate_file_extension,
    validate_session_id, get_file_size_mb, sanitize_filename
)
from utils.response_formatter import (
    format_success_response, format_error_response,
    format_upload_response, format_summary_response,
    format_insights_response, format_qa_response
)

# Initialize Flask app
# Use absolute path to frontend folder
frontend_path = os.path.join(os.path.dirname(__file__), '..', 'frontend')
app = Flask(__name__, static_folder=frontend_path, static_url_path="")
CORS(app)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE
UPLOAD_FOLDER = tempfile.gettempdir()
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# ============================================================================
# HEALTH CHECK
# ============================================================================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return format_success_response({
        "status": "healthy",
        "model": OPENROUTER_MODEL
    }, "Server is running")


# ============================================================================
# FILE UPLOAD & DOCUMENT MANAGEMENT
# ============================================================================

@app.route('/api/upload', methods=['POST'])
def upload_document():
    """
    Upload and process document.
    
    Returns:
        session_id, file_name, text_length
    """
    try:
        # Validate API key
        if not validate_api_key(OPENROUTER_API_KEY):
            return jsonify(format_error_response(
                "Invalid or missing OpenRouter API key",
                "Set OPENROUTER_API_KEY environment variable"
            )), 400
        
        # Check file in request
        if 'file' not in request.files:
            return jsonify(format_error_response(
                "No file part in request",
                "Please provide a file"
            )), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify(format_error_response(
                "No file selected",
                "Please select a file to upload"
            )), 400
        
        # Validate file extension
        if not validate_file_extension(file.filename, ALLOWED_EXTENSIONS):
            return jsonify(format_error_response(
                f"File type not supported",
                f"Supported types: {', '.join(ALLOWED_EXTENSIONS)}"
            )), 400
        
        # Save file temporarily
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Validate file
        is_valid, error = validate_file(file_path, ALLOWED_EXTENSIONS)
        if not is_valid:
            os.remove(file_path)
            return jsonify(format_error_response(
                "File validation failed",
                error
            )), 400
        
        # Check file size
        file_size_mb = get_file_size_mb(file_path)
        if file_size_mb > MAX_FILE_SIZE / (1024 * 1024):
            os.remove(file_path)
            return jsonify(format_error_response(
                "File too large",
                f"Maximum size: {MAX_FILE_SIZE / (1024 * 1024):.0f} MB"
            )), 400
        
        # Extract text
        file_type = filename.split('.')[-1].lower()
        raw_text = extract_text(file_path, file_type)
        
        if not raw_text.strip():
            os.remove(file_path)
            return jsonify(format_error_response(
                "No text content extracted",
                "File appears to be empty or unreadable"
            )), 400
        
        # Clean text
        cleaned_text = clean_text(raw_text)
        
        # Chunk text
        chunks = smart_chunk(cleaned_text, min_size=500, max_size=1000)
        
        if not chunks:
            chunks = [cleaned_text]  # Fallback to full text
        
        # Create session
        session_id = memory_store.create_session(filename, cleaned_text, chunks)
        
        # Clean up temp file
        os.remove(file_path)
        
        return jsonify(format_upload_response(
            session_id,
            filename,
            len(cleaned_text)
        )), 200
    
    except Exception as e:
        return jsonify(format_error_response(
            "Error processing file",
            str(e)
        )), 500


@app.route('/api/sessions/<session_id>', methods=['GET'])
def get_session_info(session_id):
    """Get session information."""
    if not validate_session_id(session_id):
        return jsonify(format_error_response(
            "Invalid session ID format"
        )), 400
    
    session = memory_store.get_session(session_id)
    if not session:
        return jsonify(format_error_response(
            "Session not found"
        )), 404
    
    return jsonify(format_success_response({
        "session_id": session_id,
        "file_name": session['file_name'],
        "text_length": len(session['text']),
        "chunks_count": len(session['chunks']),
        "summaries": {k: v is not None for k, v in session['summaries'].items()},
        "insights_available": session['insights'] is not None,
        "chat_messages": len(session['chat_history']),
        "created_at": session['created_at']
    })), 200


@app.route('/api/sessions/<session_id>', methods=['DELETE'])
def delete_session(session_id):
    """Delete a session."""
    if not validate_session_id(session_id):
        return jsonify(format_error_response(
            "Invalid session ID format"
        )), 400
    
    success = memory_store.delete_session(session_id)
    
    if success:
        return jsonify(format_success_response(
            {"session_id": session_id},
            "Session deleted successfully"
        )), 200
    else:
        return jsonify(format_error_response(
            "Session not found"
        )), 404


# ============================================================================
# SUMMARIZATION
# ============================================================================

@app.route('/api/summarize/<session_id>/<level>', methods=['GET'])
def get_summary(session_id, level):
    """Get summary for a specific level (low, medium, high)."""
    if not validate_session_id(session_id):
        return jsonify(format_error_response(
            "Invalid session ID format"
        )), 400
    
    if level not in ['low', 'medium', 'high']:
        return jsonify(format_error_response(
            f"Invalid summary level: {level}",
            "Allowed: low, medium, high"
        )), 400
    
    session = memory_store.get_session(session_id)
    if not session:
        return jsonify(format_error_response(
            "Session not found"
        )), 404
    
    # Check if summary already exists
    cached_summary = memory_store.get_summary(session_id, level)
    if cached_summary:
        return jsonify(format_summary_response({
            level: cached_summary
        })), 200
    
    try:
        text = session['text']
        chunks = session['chunks']
        
        if level == 'low':
            summary = summarizer.summarize_low(text, chunks)
        elif level == 'medium':
            summary = summarizer.summarize_medium(text, chunks)
        else:  # high
            summary = summarizer.summarize_high(text, chunks)
        
        # Cache summary
        memory_store.update_summary(session_id, level, summary)
        
        return jsonify(format_summary_response({
            level: summary
        })), 200
    
    except Exception as e:
        return jsonify(format_error_response(
            "Error generating summary",
            str(e)
        )), 500


@app.route('/api/summarize/<session_id>', methods=['GET'])
def get_all_summaries(session_id):
    """Get all 3-level summaries."""
    if not validate_session_id(session_id):
        return jsonify(format_error_response(
            "Invalid session ID format"
        )), 400
    
    session = memory_store.get_session(session_id)
    if not session:
        return jsonify(format_error_response(
            "Session not found"
        )), 404
    
    try:
        text = session['text']
        chunks = session['chunks']
        
        summaries = summarizer.summarize_all_levels(text, chunks)
        
        # Cache all summaries
        for level in ['low', 'medium', 'high']:
            memory_store.update_summary(session_id, level, summaries[level])
        
        return jsonify(format_success_response({
            "summaries": summaries
        }, "All summaries generated successfully")), 200
    
    except Exception as e:
        return jsonify(format_error_response(
            "Error generating summaries",
            str(e)
        )), 500


# ============================================================================
# INSIGHTS
# ============================================================================

@app.route('/api/insights/<session_id>', methods=['GET'])
def get_insights(session_id):
    """Get document insights."""
    if not validate_session_id(session_id):
        return jsonify(format_error_response(
            "Invalid session ID format"
        )), 400
    
    session = memory_store.get_session(session_id)
    if not session:
        return jsonify(format_error_response(
            "Session not found"
        )), 404
    
    # Check if insights already cached
    cached_insights = memory_store.get_insights(session_id)
    if cached_insights:
        return jsonify(format_insights_response(cached_insights)), 200
    
    try:
        text = session['text']
        chunks = session['chunks']
        
        insights = insight_extractor.extract_insights(text, chunks)
        
        # Cache insights
        memory_store.update_insights(session_id, insights)
        
        return jsonify(format_insights_response(insights)), 200
    
    except Exception as e:
        return jsonify(format_error_response(
            "Error extracting insights",
            str(e)
        )), 500


# ============================================================================
# QUESTION ANSWERING
# ============================================================================

@app.route('/api/ask/<session_id>', methods=['POST'])
def ask_question(session_id):
    """Answer question based on document."""
    if not validate_session_id(session_id):
        return jsonify(format_error_response(
            "Invalid session ID format"
        )), 400
    
    session = memory_store.get_session(session_id)
    if not session:
        return jsonify(format_error_response(
            "Session not found"
        )), 404
    
    data = request.get_json()
    if not data or 'question' not in data:
        return jsonify(format_error_response(
            "Missing question in request body"
        )), 400
    
    question = data['question'].strip()
    if not question:
        return jsonify(format_error_response(
            "Question cannot be empty"
        )), 400
    
    try:
        text = session['text']
        chunks = session['chunks']
        
        # Answer question
        answer = qa_engine.answer_question(question, text, chunks)
        
        # Add to chat history
        memory_store.add_chat_message(session_id, 'user', question)
        memory_store.add_chat_message(session_id, 'assistant', answer)
        
        return jsonify(format_qa_response(question, answer)), 200
    
    except Exception as e:
        return jsonify(format_error_response(
            "Error answering question",
            str(e)
        )), 500


@app.route('/api/chat/<session_id>', methods=['GET'])
def get_chat_history(session_id):
    """Get chat history for a session."""
    if not validate_session_id(session_id):
        return jsonify(format_error_response(
            "Invalid session ID format"
        )), 400
    
    history = memory_store.get_chat_history(session_id)
    
    return jsonify(format_success_response({
        "messages": history
    }, "Chat history retrieved")), 200


# ============================================================================
# STATIC FILES
# ============================================================================

@app.route('/', methods=['GET'])
def index():
    """Serve index.html."""
    return send_from_directory(app.static_folder, 'index.html')


@app.route('/<path:path>', methods=['GET'])
def serve_static(path):
    """Serve static files."""
    return send_from_directory(app.static_folder, path)


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large error."""
    return jsonify(format_error_response(
        "File too large",
        f"Maximum size: {MAX_FILE_SIZE / (1024 * 1024):.0f} MB"
    )), 413


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    # Try to serve index.html for SPA routing
    try:
        return send_from_directory(app.static_folder, 'index.html')
    except:
        return jsonify(format_error_response(
            "Not found",
            "The requested resource does not exist"
        )), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify(format_error_response(
        "Internal server error",
        str(error)
    )), 500


# ============================================================================
# RUN SERVER
# ============================================================================

if __name__ == '__main__':
    print(f"Starting Document Summarizer Agent Server...")
    print(f"API Key configured: {bool(OPENROUTER_API_KEY and OPENROUTER_API_KEY != 'YOUR_OPENROUTER_KEY')}")
    print(f"Model: {OPENROUTER_MODEL}")
    print(f"Server running at http://{HOST}:{PORT}")
    
    app.run(host=HOST, port=PORT, debug=False, use_reloader=False)
