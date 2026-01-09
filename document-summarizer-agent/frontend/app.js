/**
 * DOCUMENT SUMMARIZER AGENT - FRONTEND APPLICATION
 * Professional UI with dynamic interactions
 */

// ============================================================================
// STATE MANAGEMENT
// ============================================================================

const AppState = {
    sessionId: null,
    fileName: null,
    fileSize: null,
    currentSummaryLevel: 'low',
    isLoading: false,
    documentLoaded: false,
    
    // Initialize state
    init() {
        this.sessionId = null;
        this.fileName = null;
        this.fileSize = null;
        this.currentSummaryLevel = 'low';
        this.isLoading = false;
        this.documentLoaded = false;
    },
    
    // Set document session
    setSession(sessionId, fileName, fileSize) {
        this.sessionId = sessionId;
        this.fileName = fileName;
        this.fileSize = fileSize;
        this.documentLoaded = true;
    },
    
    // Clear session
    clearSession() {
        this.init();
    }
};

// ============================================================================
// DOM ELEMENTS
// ============================================================================

const DOM = {
    // Upload
    uploadArea: document.getElementById('uploadArea'),
    fileInput: document.getElementById('fileInput'),
    uploadStatus: document.getElementById('uploadStatus'),
    uploadStatusText: document.getElementById('uploadStatusText'),
    
    // Summary
    summarySection: document.getElementById('summarySection'),
    tabButtons: document.querySelectorAll('.tab-button'),
    summaryLoading: document.getElementById('summaryLoading'),
    summaryText: document.getElementById('summaryText'),
    
    // Insights
    insightsSection: document.getElementById('insightsSection'),
    insightsLoading: document.getElementById('insightsLoading'),
    insightsText: document.getElementById('insightsText'),
    
    // Q&A
    qaSection: document.getElementById('qaSection'),
    chatContainer: document.getElementById('chatContainer'),
    questionInput: document.getElementById('questionInput'),
    askButton: document.getElementById('askButton'),
    
    // Actions
    actionsSection: document.getElementById('actionsSection'),
    clearButton: document.getElementById('clearButton')
};

// ============================================================================
// API CALLS
// ============================================================================

const API = {
    baseUrl: '',
    
    async uploadFile(file) {
        const formData = new FormData();
        formData.append('file', file);
        
        try {
            const response = await fetch(`${this.baseUrl}/api/upload`, {
                method: 'POST',
                body: formData
            });
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Upload failed');
            }
            
            return await response.json();
        } catch (error) {
            console.error('Upload error:', error);
            throw error;
        }
    },
    
    async getSummary(sessionId, level) {
        try {
            const response = await fetch(`${this.baseUrl}/api/summarize/${sessionId}/${level}`);
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Failed to get summary');
            }
            
            return await response.json();
        } catch (error) {
            console.error('Summary error:', error);
            throw error;
        }
    },
    
    async getInsights(sessionId) {
        try {
            const response = await fetch(`${this.baseUrl}/api/insights/${sessionId}`);
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Failed to get insights');
            }
            
            return await response.json();
        } catch (error) {
            console.error('Insights error:', error);
            throw error;
        }
    },
    
    async askQuestion(sessionId, question) {
        try {
            const response = await fetch(`${this.baseUrl}/api/ask/${sessionId}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ question })
            });
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Failed to answer question');
            }
            
            return await response.json();
        } catch (error) {
            console.error('Q&A error:', error);
            throw error;
        }
    },
    
    async deleteSession(sessionId) {
        try {
            const response = await fetch(`${this.baseUrl}/api/sessions/${sessionId}`, {
                method: 'DELETE'
            });
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Failed to delete session');
            }
            
            return await response.json();
        } catch (error) {
            console.error('Delete error:', error);
            throw error;
        }
    }
};

// ============================================================================
// UI UTILITIES
// ============================================================================

const UI = {
    showSection(element) {
        element.style.display = '';
    },
    
    hideSection(element) {
        element.style.display = 'none';
    },
    
    showStatus(message, type = 'loading') {
        DOM.uploadStatus.textContent = message;
        DOM.uploadStatus.className = `upload-status ${type}`;
        DOM.uploadStatus.style.display = 'block';
    },
    
    hideStatus() {
        DOM.uploadStatus.style.display = 'none';
    },
    
    setLoading(isLoading) {
        AppState.isLoading = isLoading;
        DOM.questionInput.disabled = !AppState.documentLoaded || isLoading;
        DOM.askButton.disabled = !AppState.documentLoaded || isLoading;
    },
    
    formatTime(isoString) {
        const date = new Date(isoString);
        return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    },
    
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    },
    
    formatText(text) {
        // Convert markdown-style bold (**text**) to <strong>
        let formatted = text
            .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
            // Convert markdown-style italic (*text*) to <em>
            .replace(/\*([^*]+)\*/g, '<em>$1</em>')
            // Convert markdown-style code (`text`) to <code>
            .replace(/`([^`]+)`/g, '<code>$1</code>')
            // Convert bullet points
            .replace(/^[-•*]\s+/gm, '• ')
            // Preserve line breaks
            .replace(/\n\n/g, '</p><p>')
            .replace(/\n/g, '<br>');
        
        // Wrap in paragraphs if not already
        if (!formatted.includes('<p>')) {
            formatted = `<p>${formatted}</p>`;
        }
        
        return formatted;
    },
    
    showPremiumLoader(container, message = 'Processing') {
        const loaderHTML = `
            <div class="premium-loader">
                <div class="loader-spinner"></div>
                <div class="loader-text">
                    <div class="loader-title">${message}<span class="loader-dots"></span></div>
                </div>
            </div>
        `;
        container.innerHTML = loaderHTML;
        container.style.color = '#3498db';
    }
};

// ============================================================================
// UPLOAD HANDLER
// ============================================================================

const UploadHandler = {
    init() {
        DOM.uploadArea.addEventListener('click', () => DOM.fileInput.click());
        DOM.fileInput.addEventListener('change', (e) => this.handleFileSelect(e));
        
        // Drag and drop
        DOM.uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            DOM.uploadArea.classList.add('drag-over');
        });
        
        DOM.uploadArea.addEventListener('dragleave', () => {
            DOM.uploadArea.classList.remove('drag-over');
        });
        
        DOM.uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            DOM.uploadArea.classList.remove('drag-over');
            
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                this.uploadFile(files[0]);
            }
        });
    },
    
    handleFileSelect(event) {
        const file = event.target.files[0];
        if (file) {
            this.uploadFile(file);
        }
    },
    
    async uploadFile(file) {
        try {
            // Validate file
            const allowedTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'text/plain'];
            const allowedExtensions = ['.pdf', '.docx', '.txt'];
            
            const ext = '.' + file.name.split('.').pop().toLowerCase();
            
            if (!allowedExtensions.includes(ext)) {
                UI.showStatus('File type not supported. Use PDF, DOCX, or TXT.', 'error');
                return;
            }
            
            if (file.size > 50 * 1024 * 1024) {
                UI.showStatus('File is too large. Maximum size is 50 MB.', 'error');
                return;
            }
            
            UI.showStatus('Uploading and processing document...', 'loading');
            UI.setLoading(true);
            
            const response = await API.uploadFile(file);
            
            if (response.status === 'success') {
                const { session_id, file_name, text_length } = response.data;
                
                // Update state
                AppState.setSession(session_id, file_name, text_length);
                
                // Update UI
                this.showDocumentInfo();
                UI.showStatus(`Document uploaded successfully! (${text_length} characters)`, 'success');
                
                // Auto-load summary
                setTimeout(() => {
                    UI.hideStatus();
                    SummaryHandler.loadSummary('low');
                    InsightsHandler.loadInsights();
                }, 1000);
            }
        } catch (error) {
            UI.showStatus(`Error: ${error.message}`, 'error');
        } finally {
            UI.setLoading(false);
        }
    },
    
    showDocumentInfo() {
        UI.showSection(DOM.summarySection);
        UI.showSection(DOM.insightsSection);
        UI.showSection(DOM.qaSection);
        UI.showSection(DOM.actionsSection);
        
        // Enable Q&A
        DOM.questionInput.disabled = false;
        DOM.askButton.disabled = false;
    }
};

// ============================================================================
// SUMMARY HANDLER
// ============================================================================

const SummaryHandler = {
    init() {
        DOM.tabButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                const level = e.currentTarget.dataset.level;
                this.switchTab(level);
                this.loadSummary(level);
            });
        });
    },
    
    switchTab(level) {
        DOM.tabButtons.forEach(btn => {
            btn.classList.toggle('active', btn.dataset.level === level);
        });
        AppState.currentSummaryLevel = level;
    },
    
    async loadSummary(level) {
        if (!AppState.documentLoaded) return;
        
        try {
            DOM.summaryLoading.style.display = '';
            DOM.summaryText.style.display = 'none';
            DOM.summaryText.style.color = '#333';
            
            // Show premium loading animation
            UI.showPremiumLoader(DOM.summaryText, 'Processing Summary');
            DOM.summaryText.style.display = '';
            
            const response = await API.getSummary(AppState.sessionId, level);
            
            if (response.status === 'success') {
                const summary = response.data.summaries[level];
                DOM.summaryText.innerHTML = UI.formatText(summary);
                DOM.summaryText.style.color = '#333';
                
                DOM.summaryLoading.style.display = 'none';
                DOM.summaryText.style.display = '';
            }
        } catch (error) {
            let errorMsg = error.message;
            
            // Provide user-friendly error messages
            if (errorMsg.includes('Rate limited') || errorMsg.includes('rate limit')) {
                errorMsg = '⏳ Free tier API is temporarily rate-limited.\n\nWait 60+ seconds and try again.\n\nConsider upgrading to a paid plan for instant processing.';
            } else if (errorMsg.includes('Failed to')) {
                errorMsg = 'Unable to generate summary. Please try again in a moment.';
            }
            
            DOM.summaryText.innerHTML = `<p style="color: #e67e22;">${errorMsg}</p>`;
            DOM.summaryLoading.style.display = 'none';
            DOM.summaryText.style.display = '';
        }
    }
};

// ============================================================================
// INSIGHTS HANDLER
// ============================================================================

const InsightsHandler = {
    async loadInsights() {
        if (!AppState.documentLoaded) return;
        
        try {
            DOM.insightsLoading.style.display = '';
            DOM.insightsText.style.display = 'none';
            
            // Show premium loading animation
            UI.showPremiumLoader(DOM.insightsText, 'Extracting Insights');
            DOM.insightsText.style.display = '';
            
            const response = await API.getInsights(AppState.sessionId);
            
            if (response.status === 'success') {
                const insights = response.data.insights;
                DOM.insightsText.innerHTML = UI.formatText(insights);
                DOM.insightsText.style.color = '#333';
                
                DOM.insightsLoading.style.display = 'none';
                DOM.insightsText.style.display = '';
            }
        } catch (error) {
            let errorMsg = error.message;
            
            // Provide user-friendly error messages
            if (errorMsg.includes('Rate limited') || errorMsg.includes('rate limit')) {
                errorMsg = '⏳ Free tier API is temporarily rate-limited.\n\nWait 60+ seconds and try again.\n\nConsider upgrading to a paid plan for instant processing.';
            } else if (errorMsg.includes('Failed to')) {
                errorMsg = 'Unable to extract insights. Please try again in a moment.';
            }
            
            DOM.insightsText.innerHTML = `<p style="color: #e67e22;">${errorMsg}</p>`;
            DOM.insightsLoading.style.display = 'none';
            DOM.insightsText.style.display = '';
        }
    }
};

// ============================================================================
// Q&A HANDLER
// ============================================================================

const QAHandler = {
    init() {
        DOM.questionInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !AppState.isLoading) {
                this.askQuestion();
            }
        });
        
        DOM.askButton.addEventListener('click', () => {
            this.askQuestion();
        });
    },
    
    async askQuestion() {
        const question = DOM.questionInput.value.trim();
        
        if (!question) return;
        
        try {
            UI.setLoading(true);
            
            // Add user message to chat
            this.addMessage('user', question);
            DOM.questionInput.value = '';
            
            // Create a premium loading message in chat
            const loadingDiv = document.createElement('div');
            loadingDiv.className = 'chat-message assistant';
            const loaderHTML = `
                <div class="message-content" style="padding: 20px 24px;">
                    <div style="display: flex; align-items: center; gap: 16px;">
                        <div class="loader-spinner" style="width: 40px; height: 40px; margin: 0;"></div>
                        <div>
                            <div style="font-weight: 600; color: var(--color-text); margin-bottom: 4px;">Processing your question</div>
                        </div>
                    </div>
                </div>
            `;
            loadingDiv.innerHTML = loaderHTML;
            const timeDiv = document.createElement('div');
            timeDiv.className = 'message-time';
            timeDiv.textContent = UI.formatTime(new Date().toISOString());
            loadingDiv.appendChild(timeDiv);
            DOM.chatContainer.appendChild(loadingDiv);
            DOM.chatContainer.scrollTop = DOM.chatContainer.scrollHeight;
            
            // Get answer from API
            const response = await API.askQuestion(AppState.sessionId, question);
            
            if (response.status === 'success') {
                // Remove the waiting message
                const lastMessage = DOM.chatContainer.lastElementChild;
                if (lastMessage && lastMessage.querySelector('.loader-spinner')) {
                    lastMessage.remove();
                }
                
                const answer = response.data.answer;
                this.addMessage('assistant', answer);
            }
        } catch (error) {
            // Remove the waiting message
            const lastMessage = DOM.chatContainer.lastElementChild;
            if (lastMessage && lastMessage.querySelector('.loader-spinner')) {
                lastMessage.remove();
            }
            
            let errorMsg = error.message;
            
            // Provide user-friendly error messages
            if (errorMsg.includes('Rate limited') || errorMsg.includes('rate limit')) {
                errorMsg = '⏳ Free tier API is temporarily rate-limited.\n\nWait 60+ seconds and try your question again.\n\nConsider upgrading to a paid plan for instant responses.';
            } else if (errorMsg.includes('Failed to')) {
                errorMsg = 'Unable to answer your question at this moment. Please try again in a moment.';
            } else if (errorMsg.includes('Not found')) {
                errorMsg = 'Session expired. Please upload a document again.';
            }
            
            this.addMessage('assistant', errorMsg);
        } finally {
            UI.setLoading(false);
            DOM.questionInput.focus();
        }
    },
    
    addMessage(role, content) {
        // Remove placeholder if exists
        const placeholder = DOM.chatContainer.querySelector('.chat-placeholder');
        if (placeholder) {
            placeholder.remove();
        }
        
        // Create message element
        const messageDiv = document.createElement('div');
        messageDiv.className = `chat-message ${role}`;
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        
        // Add error styling if message contains warning
        if (content.includes('⚠️')) {
            contentDiv.style.color = '#e74c3c';
            contentDiv.style.fontStyle = 'italic';
        }
        
        // For assistant responses, render formatted HTML; for user messages, keep as plain text
        if (role === 'assistant') {
            contentDiv.innerHTML = UI.formatText(content);
        } else {
            contentDiv.textContent = content;
        }
        
        messageDiv.appendChild(contentDiv);
        
        // Add timestamp
        const timeDiv = document.createElement('div');
        timeDiv.className = 'message-time';
        timeDiv.textContent = UI.formatTime(new Date().toISOString());
        messageDiv.appendChild(timeDiv);
        
        DOM.chatContainer.appendChild(messageDiv);
        DOM.chatContainer.scrollTop = DOM.chatContainer.scrollHeight;
    }
};

// ============================================================================
// SESSION HANDLER
// ============================================================================

const SessionHandler = {
    init() {
        DOM.clearButton.addEventListener('click', () => {
            this.clearSession();
        });
    },
    
    async clearSession() {
        if (!AppState.documentLoaded) return;
        
        if (!confirm('Are you sure you want to clear this session?')) {
            return;
        }
        
        try {
            await API.deleteSession(AppState.sessionId);
            this.resetUI();
        } catch (error) {
            alert(`Error clearing session: ${error.message}`);
        }
    },
    
    resetUI() {
        // Clear state
        AppState.clearSession();
        
        // Hide sections
        UI.hideSection(DOM.summarySection);
        UI.hideSection(DOM.insightsSection);
        UI.hideSection(DOM.qaSection);
        UI.hideSection(DOM.actionsSection);
        
        // Clear inputs
        DOM.fileInput.value = '';
        DOM.questionInput.value = '';
        DOM.chatContainer.innerHTML = `
            <div class="chat-placeholder">
                <p>Ask your first question about the document...</p>
            </div>
        `;
        DOM.summaryText.textContent = '';
        DOM.insightsText.textContent = '';
        
        // Reset buttons
        DOM.questionInput.disabled = true;
        DOM.askButton.disabled = true;
        
        // Hide status
        UI.hideStatus();
    }
};

// ============================================================================
// INITIALIZATION
// ============================================================================

document.addEventListener('DOMContentLoaded', () => {
    console.log('Document Summarizer Agent initialized');
    
    UploadHandler.init();
    SummaryHandler.init();
    QAHandler.init();
    SessionHandler.init();
    
    // Initial state
    AppState.init();
    UI.setLoading(false);
});
