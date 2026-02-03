let currentMode = 'sequential';
const chatWindow = document.getElementById('chat-window');
const userInput = document.getElementById('user-input');

function setMode(mode) {
    currentMode = mode;
    document.getElementById('btn-seq').classList.toggle('active', mode === 'sequential');
    document.getElementById('btn-trans').classList.toggle('active', mode === 'transformer');

    addMessage('bot', `Mode switched to **${mode.toUpperCase()}**. How can I help you using this model?`);
}

function handleKeyPress(e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
}

async function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    userInput.value = '';
    addMessage('user', text);

    // Show typing indicator
    const typingId = showTypingIndicator();

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: text,
                mode: currentMode
            })
        });

        const data = await response.json();
        removeTypingIndicator(typingId);

        if (data.response) {
            addMessage('bot', data.response);
        } else {
            addMessage('bot', "Error: Could not get a valid response from the server.");
        }
    } catch (error) {
        removeTypingIndicator(typingId);
        addMessage('bot', `Error: Backend server is not reachable. Make sure \`app.py\` is running and you are accessing the app via http://localhost:5001. ${error.message || ''}`);
        console.error('Fetch error:', error);
    }
}

function addMessage(sender, text) {
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${sender}-message`;

    const avatar = document.createElement('div');
    avatar.className = 'avatar';
    avatar.textContent = sender === 'bot' ? 'B' : 'U';

    const textDiv = document.createElement('div');
    textDiv.className = 'text';

    // Ensure text is a string to avoid .replace errors
    const stringText = typeof text === 'string' ? text : JSON.stringify(text);
    textDiv.innerHTML = formatText(stringText);

    msgDiv.appendChild(avatar);
    msgDiv.appendChild(textDiv);

    chatWindow.appendChild(msgDiv);
    scrollToBottom();
}

function formatText(text) {
    // Simple bold formatting
    return text.toString().replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
}

function showTypingIndicator() {
    const id = 'typing-' + Date.now();
    const msgDiv = document.createElement('div');
    msgDiv.className = 'message bot-message';
    msgDiv.id = id;

    msgDiv.innerHTML = `
        <div class="avatar">B</div>
        <div class="text">
            <div class="typing">
                <span></span><span></span><span></span>
            </div>
        </div>
    `;

    chatWindow.appendChild(msgDiv);
    scrollToBottom();
    return id;
}

function removeTypingIndicator(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}

function scrollToBottom() {
    chatWindow.scrollTop = chatWindow.scrollHeight;
}
