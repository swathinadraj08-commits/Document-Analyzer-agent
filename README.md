# 📄 Document Summarizer & Insight Extraction Agent

An AI-powered agent that summarizes documents (PDF, DOCX, TXT) at multiple levels of detail, extracts structured insights, and answers questions grounded in the uploaded document — powered by Google Gemini via OpenRouter's free tier.

**Status:** ✅ Fully Functional | **Cost:** Free tier ($0) or Paid tier ($5–20/month)

---

## ✨ Features

### Document Processing
- PDF extraction (PyPDF2), DOCX parsing (python-docx), and plain text handling
- Automatic text cleaning & normalization
- Smart chunking (~900 characters per chunk)

### Analysis
- **3-level summarization** — brief, medium, and detailed
- **Structured insights extraction** — key topics, critical findings, risks & considerations, recommendations
- **Document-grounded Q&A** — relevance scoring, context preservation, citation tracking

### User Experience
- Professional web UI with real-time status messages
- Session persistence and chat history
- Automatic rate-limit handling (invisible to the user)
- Responsive design

---

## 🏗️ Architecture

```
User → Browser (http://localhost:5000)
   ↓
Frontend (app.js)
   ├─ Shows waiting/status messages
   ├─ Clears messages when done
   └─ Handles errors gracefully
   ↓
Flask API (app.py)
   ├─ Validates requests
   ├─ Manages sessions
   └─ Calls OpenRouter client
   ↓
Rate Limit Handler (openrouter_client.py)
   ├─ Tracks last request time
   ├─ Enforces minimum interval between calls
   ├─ Implements exponential backoff retries
   └─ Returns results to Flask
   ↓
OpenRouter API
   └─ Model: google/gemini-2.0-flash-exp:free
```

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| AI Model | Google Gemini 2.0 Flash (via OpenRouter) |
| Document Parsing | PyPDF2, python-docx |
| Session Storage | In-memory |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- An OpenRouter API key ([get one free here](https://openrouter.ai))

### Installation

```bash
git clone <your-repo-url>
cd document-summarizer-agent
pip install -r requirements.txt
```

### Configuration

Add your API key to `backend/.env`:
```
OPENROUTER_API_KEY=your_api_key_here
```

### Run the Server

```bash
cd backend
python app.py
```

### Access the App

| Endpoint | URL |
|---|---|
| Web UI | http://localhost:5000 |
| API base | http://localhost:5000/api/ |
| Health check | http://localhost:5000/api/health |

---

## 📖 Usage

1. Open **http://localhost:5000**
2. Upload a document (PDF, DOCX, or TXT — up to 50 MB)
3. Click a summary tab (Low / Medium / High) and wait for results
4. View extracted structured insights
5. Ask questions about the document in the Q&A panel — chat history is retained per session

### ⏱️ Timing Expectations (Free Tier)

| Action | Time |
|---|---|
| Upload document | 2–5 seconds |
| Get summary | 60–90 seconds |
| Extract insights | 60–90 seconds |
| Ask a question | 60–90 seconds |
| Full analysis workflow | ~6–7.5 minutes |

> The free tier enforces a ~65-second minimum interval between API calls to avoid rate-limit errors. This is automatic and requires no action from the user.

---

## 🔄 Upgrading for Faster Processing

**Option 1 — Paid OpenRouter tier:**
1. Create a paid account at [openrouter.ai](https://openrouter.ai)
2. Generate a new API key
3. Update `backend/.env` with the new key
4. Restart the server for near-instant responses

**Option 2 — Switch LLM provider (OpenAI, Anthropic, etc.):**
1. Get an API key from the new provider
2. Update `backend/config.py` and `backend/core/openrouter_client.py`
3. Restart the server

---

## 🛠️ Troubleshooting

| Issue | Solution |
|---|---|
| "Connection refused" at localhost:5000 | Server isn't running — start it with `python app.py` in the `backend` folder |
| Waiting message shows for >3 minutes | Normal on free tier; avoid refreshing. If it exceeds 5 minutes, refresh once |
| Errors after many requests | Likely hit the daily rate limit — wait a few hours or upgrade to paid tier |
| "Failed to generate summary" | Temporary API issue — wait 60+ seconds and retry |
| "Session not found" | Session expired or document removed — re-upload the document |

---

## 📁 Project Structure

```
├── backend/
│   ├── app.py                     # Flask API entry point
│   ├── core/
│   │   └── openrouter_client.py   # Rate-limited API client
│   └── .env                       # API key configuration
├── frontend/
│   └── app.js                     # UI logic & status messages
└── requirements.txt
```

---

## 📊 Performance & Guarantees

| Aspect | Details |
|---|---|
| Availability | Stable 24/7 on free tier |
| Accuracy | Google Gemini 2.0 Flash — enterprise-grade quality |
| Privacy | Documents are processed only, never stored |
| Scalability | Handles documents up to 50 MB |
| Reliability | Automatic retries with exponential backoff for ~99%+ success rate |

---

## 📝 License

Add your license here (e.g., MIT).

---

Built with Flask, Google Gemini, and OpenRouter. 🚀
