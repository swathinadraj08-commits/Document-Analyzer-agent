# Document Summarizer Agent - Complete Setup Guide

## Quick Setup (5 Minutes)

### Windows Users
1. Download and unzip the project
2. Double-click `start.bat`
3. Follow the on-screen instructions
4. Open browser to `http://localhost:5000`

### Mac/Linux Users
1. Open terminal in project folder
2. Run: `chmod +x start.sh && ./start.sh`
3. Follow the on-screen instructions
4. Open browser to `http://localhost:5000`

---

## Manual Setup

### Step 1: Get OpenRouter API Key
1. Visit https://openrouter.ai/
2. Sign up (free account)
3. Copy your API key from dashboard

### Step 2: Install Python Dependencies
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

### Step 3: Configure API Key
Create `backend/.env`:
```
OPENROUTER_API_KEY=your_key_here
DEBUG=True
PORT=5000
HOST=0.0.0.0
```

### Step 4: Start Server
```bash
python app.py
```

Visit: `http://localhost:5000`

---

## Testing the Application

### Test Document 1: PDF
- Create or use an existing PDF
- Recommended: Business reports, research papers, technical docs

### Test Document 2: DOCX
- Create a Word document with content
- Add multiple sections for better medium/high summaries

### Test Document 3: TXT
- Create a `.txt` file with multi-paragraph content
- At least 2-3KB for best results

### Test Queries
Once document is uploaded, try questions like:
- "What is the main topic of this document?"
- "What are the key findings?"
- "What risks are mentioned?"
- "What recommendations are provided?"

---

## Troubleshooting

### Port Already in Use
```bash
# Change PORT in .env
PORT=5001
```

### API Key Issues
- Verify key from openrouter.ai dashboard
- Check for spaces before/after key in .env
- Test with: `curl https://openrouter.ai/api/v1/models` (with header)

### File Upload Fails
- Check file size (max 50 MB)
- Verify file format (PDF, DOCX, TXT)
- Try different file

### No Summary Generated
- Wait 10+ seconds (API processing)
- Check browser console for errors (F12)
- Verify API key is valid

### Chat Input Disabled
- Upload a document first
- Refresh page if stuck

---

## Performance Tips

1. **Faster Summaries**: Use Low Level first
2. **Better Insights**: Use longer documents (500+ words)
3. **Faster Q&A**: Ask specific questions with keywords from doc
4. **Lower Latency**: Use clear, concise prompts

---

## Project Details

### File Structure
```
project-root/
├── backend/
│   ├── app.py (Flask server - START HERE)
│   ├── config.py (Configuration)
│   ├── requirements.txt (Dependencies)
│   ├── core/ (Document processing)
│   │   ├── file_loader.py
│   │   ├── text_cleaner.py
│   │   ├── chunker.py
│   │   ├── memory_store.py
│   │   ├── summarizer.py
│   │   ├── insights.py
│   │   ├── qa_engine.py
│   │   └── openrouter_client.py
│   └── utils/ (Helpers)
│       ├── validators.py
│       └── response_formatter.py
│
├── frontend/
│   ├── index.html (UI)
│   ├── styles.css (Professional styling)
│   ├── app.js (JavaScript logic)
│   └── icons/ (SVG graphics)
│
└── README.md (Full documentation)
```

### API Architecture
- **REST API**: Flask with CORS support
- **Session Management**: In-memory storage per document
- **LLM Integration**: OpenRouter (free tier)
- **Model**: Google Gemini 2.0 Flash (optimized for speed)

### Processing Pipeline
```
File Upload
    ↓
Extract Text (file_loader.py)
    ↓
Clean & Normalize (text_cleaner.py)
    ↓
Smart Chunking (chunker.py)
    ↓
Create Session (memory_store.py)
    ↓
Ready for Processing ✓
    ↓
┌─────────────────────────────────┐
│  Summarization  │  Insights  │ Q&A │
└─────────────────────────────────┘
```

---

## API Endpoints Cheat Sheet

### Upload Document
```bash
curl -X POST http://localhost:5000/api/upload \
  -F "file=@document.pdf"
```

### Get Summary
```bash
curl http://localhost:5000/api/summarize/{session_id}/low
curl http://localhost:5000/api/summarize/{session_id}/medium
curl http://localhost:5000/api/summarize/{session_id}/high
```

### Get Insights
```bash
curl http://localhost:5000/api/insights/{session_id}
```

### Ask Question
```bash
curl -X POST http://localhost:5000/api/ask/{session_id} \
  -H "Content-Type: application/json" \
  -d '{"question":"What is the main topic?"}'
```

---

## Customization

### Change Summary Prompts
Edit `backend/core/summarizer.py`:
```python
def summarize_low(self, text):
    user_prompt = "Your custom prompt here"
```

### Adjust Chunk Size
Edit `backend/config.py`:
```python
CHUNK_SIZE = 1200  # Increase for longer chunks
CHUNK_OVERLAP = 200
```

### Change LLM Parameters
Edit `backend/config.py`:
```python
TEMPERATURE = 0.5  # Higher = more creative
MAX_TOKENS = 3000  # Longer responses
```

### Modify UI Styling
Edit `frontend/styles.css` - uses CSS variables:
```css
:root {
    --color-primary: #2563eb;
    --color-secondary: #6366f1;
    /* ... etc ... */
}
```

---

## Production Deployment

### Heroku
```bash
git init
git add .
git commit -m "Initial commit"
heroku create your-app-name
git push heroku main
```

### Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install -r backend/requirements.txt
EXPOSE 5000
CMD ["python", "backend/app.py"]
```

### AWS / Azure
- Use managed container services
- Set environment variables via dashboard
- Enable HTTPS
- Add rate limiting

---

## Security Checklist

- [ ] Never commit `.env` file
- [ ] Use strong, unique API keys
- [ ] Enable HTTPS for production
- [ ] Add authentication if multi-user
- [ ] Implement rate limiting
- [ ] Validate all file uploads
- [ ] Sanitize user inputs
- [ ] Enable CORS only for trusted origins

---

## Monitoring & Logging

### Enable Detailed Logging
Add to `backend/app.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Monitor API Calls
Check browser DevTools (F12) → Network tab

### View Error Logs
Terminal output shows all errors and warnings

---

## FAQ

**Q: Can I use this offline?**
A: No, requires OpenRouter API connection

**Q: How long documents can I upload?**
A: Up to 50 MB (limited by config)

**Q: Is my document stored?**
A: Only in memory for current session

**Q: Can I use different LLM?**
A: Yes, modify `openrouter_client.py`

**Q: How much does it cost?**
A: Free tier with rate limits

**Q: Can I deploy to production?**
A: Yes, add HTTPS, auth, and rate limiting

---

## Support & Resources

- **API Docs**: https://openrouter.ai/docs
- **Flask Docs**: https://flask.palletsprojects.com/
- **Issues**: GitHub issue tracker
- **Community**: OpenRouter Discord

---

## Version Information

- **Version**: 1.0.0
- **Python**: 3.8+
- **Flask**: 2.3.3
- **Model**: Gemini 2.0 Flash (free)
- **Status**: Production Ready

---

**Happy Document Analyzing!** 🚀
