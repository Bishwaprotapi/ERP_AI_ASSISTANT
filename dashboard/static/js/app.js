// Global state
let currentSessionId = null;
let currentLanguage = 'en';

// DOM Elements
const navButtons = document.querySelectorAll('.nav-btn');
const sections = document.querySelectorAll('.section');
const langButtons = document.querySelectorAll('.lang-btn');
const chatInput = document.getElementById('chat-input');
const sendBtn = document.getElementById('send-btn');
const newChatBtn = document.getElementById('new-chat-btn');
const chatMessages = document.getElementById('chat-messages');
const uploadForm = document.getElementById('upload-form');
const fileInput = document.getElementById('file-input');
const categorySelect = document.getElementById('category-select');
const uploadStatus = document.getElementById('upload-status');
const documentsList = document.getElementById('documents-list');
const buildIndexBtn = document.getElementById('build-index-btn');
const syncDocsBtn = document.getElementById('sync-docs-btn');
const trainingStatusList = document.getElementById('training-status-list');
const refreshHealthBtn = document.getElementById('refresh-health-btn');
const healthStatus = document.getElementById('health-status');

// Navigation
navButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        const section = btn.dataset.section;
        
        // Update active nav button
        navButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        
        // Show corresponding section
        sections.forEach(s => s.classList.remove('active'));
        document.getElementById(`${section}-section`).classList.add('active');
        
        // Load section data
        if (section === 'history') loadHistory();
        if (section === 'upload') loadDocuments();
        if (section === 'training') loadTrainingStatus();
        if (section === 'health') loadHealthStatus();
    });
});

// Language toggle
langButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        langButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentLanguage = btn.id.replace('lang-', '');
    });
});

// Chat functionality
sendBtn.addEventListener('click', sendMessage);
chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

newChatBtn.addEventListener('click', startNewChat);

async function sendMessage() {
    const message = chatInput.value.trim();
    if (!message) return;
    
    // Add user message to chat
    addMessage('user', message);
    chatInput.value = '';
    
    // Show loading indicator
    const loadingId = addLoadingIndicator();
    
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: message,
                session_id: currentSessionId,
                language: currentLanguage
            })
        });
        
        const data = await response.json();
        
        // Remove loading indicator
        removeLoadingIndicator(loadingId);
        
        if (data.error) {
            addMessage('assistant', 'Error: ' + data.error);
        } else {
            currentSessionId = data.session_id;
            addMessage('assistant', data.response);
        }
    } catch (error) {
        removeLoadingIndicator(loadingId);
        addMessage('assistant', 'Error: Failed to connect to server');
    }
}

function addMessage(role, content) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;
    messageDiv.innerHTML = `
        <div class="message-content">
            <p>${escapeHtml(content)}</p>
        </div>
    `;
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function addLoadingIndicator() {
    const id = 'loading-' + Date.now();
    const loadingDiv = document.createElement('div');
    loadingDiv.id = id;
    loadingDiv.className = 'message assistant';
    loadingDiv.innerHTML = `
        <div class="message-content">
            <p>Thinking...</p>
        </div>
    `;
    chatMessages.appendChild(loadingDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    return id;
}

function removeLoadingIndicator(id) {
    const element = document.getElementById(id);
    if (element) element.remove();
}

function startNewChat() {
    currentSessionId = null;
    chatMessages.innerHTML = `
        <div class="message assistant">
            <div class="message-content">
                <p>Hello! I'm your ERP AI Assistant. How can I help you today?</p>
            </div>
        </div>
    `;
}

async function loadHistory() {
    try {
        const response = await fetch('/api/chat/conversations');
        const data = await response.json();
        
        const historyList = document.getElementById('history-list');
        historyList.innerHTML = '';
        
        if (data.conversations.length === 0) {
            historyList.innerHTML = '<p style="color: var(--secondary-color);">No conversations yet</p>';
            return;
        }
        
        data.conversations.forEach(conv => {
            const item = document.createElement('div');
            item.className = 'history-item';
            item.innerHTML = `
                <div class="history-item-header">
                    <span>Session: ${conv.session_id.substring(0, 8)}...</span>
                    <span class="history-item-date">${new Date(conv.updated_at).toLocaleString()}</span>
                </div>
                <div class="history-item-preview">Language: ${conv.language}</div>
            `;
            item.addEventListener('click', () => loadConversation(conv.session_id));
            historyList.appendChild(item);
        });
    } catch (error) {
        console.error('Error loading history:', error);
    }
}

async function loadConversation(sessionId) {
    currentSessionId = sessionId;
    
    try {
        const response = await fetch(`/api/chat/history?session_id=${sessionId}`);
        const data = await response.json();
        
        chatMessages.innerHTML = '';
        data.history.forEach(msg => {
            addMessage(msg.role, msg.content);
        });
        
        // Switch to chat section
        navButtons.forEach(b => b.classList.remove('active'));
        document.querySelector('[data-section="chat"]').classList.add('active');
        sections.forEach(s => s.classList.remove('active'));
        document.getElementById('chat-section').classList.add('active');
    } catch (error) {
        console.error('Error loading conversation:', error);
    }
}

// Upload functionality
uploadForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const file = fileInput.files[0];
    const category = categorySelect.value;
    
    if (!file || !category) {
        showUploadStatus('Please select a file and category', 'error');
        return;
    }
    
    const formData = new FormData();
    formData.append('file', file);
    formData.append('category', category);
    
    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.error) {
            showUploadStatus('Error: ' + data.error, 'error');
        } else {
            showUploadStatus('File uploaded successfully!', 'success');
            uploadForm.reset();
            loadDocuments();
        }
    } catch (error) {
        showUploadStatus('Error: Failed to upload file', 'error');
    }
});

function showUploadStatus(message, type) {
    uploadStatus.textContent = message;
    uploadStatus.className = `upload-status ${type}`;
    setTimeout(() => {
        uploadStatus.className = 'upload-status';
    }, 5000);
}

async function loadDocuments() {
    try {
        const response = await fetch('/api/upload/documents');
        const data = await response.json();
        
        documentsList.innerHTML = '';
        
        if (data.documents.length === 0) {
            documentsList.innerHTML = '<p style="color: var(--secondary-color);">No documents uploaded yet</p>';
            return;
        }
        
        data.documents.forEach(doc => {
            const item = document.createElement('div');
            item.className = 'document-item';
            item.innerHTML = `
                <div class="document-item-info">
                    <span class="document-item-name">${escapeHtml(doc.filename)}</span>
                    <span class="document-item-meta">${doc.category} • ${doc.file_type} • ${doc.processed ? 'Processed' : 'Pending'}</span>
                </div>
            `;
            documentsList.appendChild(item);
        });
    } catch (error) {
        console.error('Error loading documents:', error);
    }
}

// Training functionality
buildIndexBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/api/train/start', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ task_type: 'index_build' })
        });
        
        const data = await response.json();
        if (data.error) {
            alert('Error: ' + data.error);
        } else {
            alert('Index build task started');
            loadTrainingStatus();
        }
    } catch (error) {
        alert('Error: Failed to start index build');
    }
});

syncDocsBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/api/train/start', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ task_type: 'document_sync' })
        });
        
        const data = await response.json();
        if (data.error) {
            alert('Error: ' + data.error);
        } else {
            alert('Document sync task started');
            loadTrainingStatus();
        }
    } catch (error) {
        alert('Error: Failed to start document sync');
    }
});

async function loadTrainingStatus() {
    try {
        const response = await fetch('/api/train/status');
        const data = await response.json();
        
        trainingStatusList.innerHTML = '';
        
        if (data.statuses.length === 0) {
            trainingStatusList.innerHTML = '<p style="color: var(--secondary-color);">No training tasks yet</p>';
            return;
        }
        
        data.statuses.forEach(status => {
            const item = document.createElement('div');
            item.className = 'training-status-item';
            item.innerHTML = `
                <div class="training-status-info">
                    <span class="training-status-type">${status.task_type}</span>
                    <span class="training-status-meta">${new Date(status.started_at).toLocaleString()}</span>
                </div>
                <span class="training-status-badge ${status.status}">${status.status}</span>
            `;
            trainingStatusList.appendChild(item);
        });
    } catch (error) {
        console.error('Error loading training status:', error);
    }
}

// Health functionality
refreshHealthBtn.addEventListener('click', loadHealthStatus);

async function loadHealthStatus() {
    try {
        const response = await fetch('/api/health');
        const data = await response.json();
        
        healthStatus.innerHTML = `
            <div class="health-overview">
                <h2>System Status</h2>
                <span class="health-status-badge ${data.status}">${data.status.toUpperCase()}</span>
            </div>
            <div class="health-components">
                ${Object.entries(data.components).map(([name, status]) => `
                    <div class="health-component">
                        <div class="health-component-name">${name}</div>
                        <div class="health-component-status ${status}">${status.toUpperCase()}</div>
                    </div>
                `).join('')}
            </div>
        `;
    } catch (error) {
        console.error('Error loading health status:', error);
    }
}

// Utility function
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Initialize
loadHealthStatus();
