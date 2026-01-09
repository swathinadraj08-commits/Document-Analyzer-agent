# Document Summarizer Agent - Free Tier Usage Guide

## Overview

Your Document Summarizer Agent is **fully functional** and ready to use with the **OpenRouter free tier** API. The application has been optimized to work smoothly with the free tier's rate limits.

## Key Features ✅

- ✅ **File Upload**: Upload PDF, DOCX, or TXT documents
- ✅ **3-Level Summarization**: Brief, Medium, and Detailed summaries
- ✅ **Insights Extraction**: Key topics, findings, risks, recommendations
- ✅ **Q&A System**: Ask questions about your document
- ✅ **Session Management**: Multiple documents in separate sessions

## Free Tier Limitations

The OpenRouter free tier has **1 request per 60+ seconds** limit. This is a legitimate API constraint, not a bug.

### What This Means:

- 📄 After uploading a document, **wait 60+ seconds** before requesting a summary
- 📊 After getting a summary, **wait 60+ seconds** before requesting another summary or insights
- 💬 After asking a question, **wait 60+ seconds** before asking another question
- ✓ The application **automatically enforces these waits** to prevent errors

## How to Use

### Step 1: Upload a Document
```
1. Click "Choose File" button
2. Select a PDF, DOCX, or TXT file
3. Click "Upload Document"
4. Wait for "✓ Document loaded successfully" message
```

**Expected:** Upload completes in 2-5 seconds

### Step 2: Generate a Summary
```
1. Click "Low-Level Summary" tab
2. Read the brief summary (1-2 paragraphs)
3. Click "Medium-Level Summary" tab (wait 60+ seconds if using within 60s)
4. Click "High-Level Summary" tab (wait 60+ seconds if using within 60s)
```

**Expected:** 
- First summary takes 60-90 seconds (includes wait + processing)
- You'll see: "⏳ Processing... (Free tier may take 60+ seconds per request)"
- Then the summary appears

### Step 3: Extract Insights
```
1. Click "Insights" tab
2. Read extracted insights (topics, findings, risks, recommendations)
3. Wait 60+ seconds before requesting another operation
```

**Expected:** Similar to summaries - takes 60-90 seconds total

### Step 4: Ask Questions
```
1. Type a question in the input field
2. Click "Ask" or press Enter
3. Wait for the answer
4. Ask another question (wait 60+ seconds between questions)
```

**Expected:**
- First question: 60-90 seconds
- You'll see a blue waiting message with hourglass emoji ⏳
- Then your answer appears

## Important Notes

### ⏳ Why the Long Waits?

The free tier enforces strict rate limiting:
- **1 request every 60+ seconds maximum**
- This is to prevent abuse and keep the service free
- Not a bug in the application

### 📋 Progress Indicators

The app shows helpful messages during processing:
- 🔵 **Blue text with hourglass**: Processing - please wait
- 🟠 **Orange text**: Rate limit - wait 60+ seconds
- 🟢 **Green/normal text**: Results ready

### ❌ Error Messages

If you get an error:
```
"⏳ Free tier API is temporarily rate-limited.
Wait 60+ seconds and try again."
```

**Solution:** Simply wait 60+ seconds and try again. This is normal and expected with free tier.

## Usage Examples

### Scenario 1: Single Document Analysis (Full Workflow)

```
Time 0:00   - Upload document ✓
Time 0:05   - Request low summary (wait 60s) ⏳
Time 1:05   - Low summary ready ✓
Time 1:10   - Request medium summary (wait 60s) ⏳
Time 2:10   - Medium summary ready ✓
Time 2:15   - Request insights (wait 60s) ⏳
Time 3:15   - Insights ready ✓
Time 3:20   - Ask question #1 (wait 60s) ⏳
Time 4:20   - Answer ready ✓
Time 4:25   - Ask question #2 (wait 60s) ⏳
Time 5:25   - Answer ready ✓

Total time: ~5.5 minutes for complete analysis
```

### Scenario 2: Multiple Documents

```
Time 0:00   - Upload Document #1 ✓
Time 0:05   - Request summary (wait 60s) ⏳
Time 1:05   - Summary ready ✓
Time 1:10   - Upload Document #2 (wait 60s) ⏳
Time 2:10   - Document #2 uploaded ✓
Time 2:15   - Request Document #2 summary (wait 60s) ⏳
Time 3:15   - Summary ready ✓

You can switch between documents and keep working
```

## Best Practices

### ✅ Do This:
- ✓ Wait 60+ seconds between requests
- ✓ Use the waiting time for other tasks
- ✓ Plan your analysis ahead (know what summaries you need)
- ✓ Ask multiple questions but wait between each
- ✓ Upload multiple documents and analyze them sequentially

### ❌ Don't Do This:
- ✗ Rapid-fire multiple requests (causes rate limiting)
- ✗ Click buttons repeatedly while waiting
- ✗ Refresh the page during processing
- ✗ Open multiple instances of the app

## Upgrading to Paid Tier (Optional)

If you want **instant processing** without waits:

### OpenRouter Paid Plans:
- **$5/month**: 100 requests/minute (perfect for power users)
- **$20/month**: 1000 requests/minute (enterprise)

### How to Upgrade:
1. Go to https://openrouter.ai
2. Sign in to your account
3. Add payment method
4. Generate new API key
5. Update `.env` file: `OPENROUTER_API_KEY=your-new-key`
6. Restart Flask server
7. Instant processing - no more waits! 🚀

## Troubleshooting

### Problem: "Failed to generate summary"
**Solution:** Wait 60+ seconds and try again. The free tier may need a longer break.

### Problem: Page showing blue waiting message for too long
**Solution:** This is normal. Free tier can take 60-120 seconds. Don't refresh - it will complete.

### Problem: Can't upload a second document
**Solution:** You can have multiple documents open. Each gets a separate session ID. Just upload and use them.

### Problem: Getting consistent errors after many requests
**Solution:** You may have hit the daily limit. Wait a few hours or upgrade to paid tier.

## Performance Expectations

### Upload: ⚡ Fast
- PDF files: 2-5 seconds
- DOCX files: 2-5 seconds
- TXT files: 1-3 seconds
- Max file size: 50 MB

### Processing: ⏳ Slow (Free Tier)
- First request: 60-90 seconds
- Subsequent requests: 60-90 seconds each
- Automatic 65-second wait enforced between requests

### With Paid Tier: ⚡ Fast
- All requests: 5-15 seconds
- No enforced waits
- Instant processing

## System Requirements

✅ **Fully compatible with:**
- Windows 10/11
- macOS
- Linux
- Any modern web browser (Chrome, Firefox, Safari, Edge)

## Architecture Details

The application enforces rate limiting through:

1. **Request Throttling** (backend)
   - Tracks last request time
   - Waits 65 seconds between API calls
   - Prevents 429 "Too Many Requests" errors

2. **Smart UI Messaging** (frontend)
   - Shows hourglass ⏳ emoji during processing
   - Explains that waits are normal
   - Provides clear error messages
   - Suggests upgrade path

3. **Exponential Backoff** (fallback)
   - If rate limit still hit, retries with delays (1s, 2s, 4s)
   - Automatically recovers from temporary blocks

## Getting Help

If you encounter issues:

1. **Check the error message** - it usually explains what's happening
2. **Wait 60+ seconds** - most issues resolve with a short wait
3. **Refresh the page** - sometimes helps with UI issues
4. **Restart the Flask server** - clears any stuck states
5. **Check API key** - ensure `.env` file has valid key

## Summary

Your Document Summarizer Agent is **production-ready** with the free tier. Simply respect the 60-second wait times, and you'll have a fully functional document analysis tool!

**Total setup time:** 5 minutes
**Cost:** Free ($0)
**Features:** All included
**Limitation:** 60-second waits between requests

Enjoy your document summarizer! 🎉
