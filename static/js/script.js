/**
 * MiniMind AI - Frontend JavaScript
 * =================================
 * 
 * Educational chatbot frontend logic for the AI4GOOD initiative.
 * Demonstrates real-time communication between frontend and AI backend.
 * 
 * Educational Purpose:
 * - Shows how frontend and backend communicate via APIs
 * - Demonstrates real-time user interface updates
 * - Illustrates error handling in web applications
 * - Provides examples of DOM manipulation and event handling
 */

// Global variables for application state
let isProcessing = false;
let messageHistory = [];
let aiExplanations = [];
let currentAIMode = 'local';
let aiModeInfo = {
    gemini: { available: false },
    local: { available: true }
};

/**
 * Initialize the application when the page loads
 * 
 * Educational Note: This is where we set up event listeners and initialize
 * the user interface. It's like preparing the "stage" for user interaction.
 */
document.addEventListener('DOMContentLoaded', function() {
    console.log('🧠 MiniMind AI Frontend Initializing...');
    
    // Set up event listeners for user interactions
    setupEventListeners();
    
    // Initialize the chat interface
    initializeChatInterface();
    
    // Check if the AI backend is ready
    checkAIStatus();
    
    console.log('✅ Frontend ready for AI interactions!');
});

/**
 * Set up all event listeners for the interface
 * 
 * Educational Purpose: Shows how web applications respond to user actions
 * like clicking buttons, pressing keys, or typing in input fields.
 */
function setupEventListeners() {
    // Send message when button is clicked
    const sendButton = document.getElementById('sendButton');
    sendButton.addEventListener('click', sendMessage);
    
    // Send message when Enter key is pressed
    const messageInput = document.getElementById('messageInput');
    messageInput.addEventListener('keypress', function(event) {
        if (event.key === 'Enter' && !event.shiftKey) {
            event.preventDefault();
            sendMessage();
        }
    });
    
    // Update character count as user types
    messageInput.addEventListener('input', updateCharacterCount);
    
    // Handle window resize for responsive design
    window.addEventListener('resize', handleResize);
    
    console.log('📡 Event listeners configured');
}

/**
 * Initialize the chat interface with welcome message and current time
 * 
 * Educational Note: This sets up the initial state of our AI chat interface.
 */
function initializeChatInterface() {
    // Set welcome message timestamp
    const welcomeMessage = document.querySelector('.ai-message .timestamp');
    if (welcomeMessage) {
        welcomeMessage.textContent = getCurrentTime();
    }
    
    // Focus on the input field for better user experience
    const messageInput = document.getElementById('messageInput');
    messageInput.focus();
    
    console.log('💬 Chat interface initialized');
}

/**
 * Check if the AI backend is ready to receive messages
 * 
 * Educational Purpose: Shows how frontend applications verify that
 * backend services are available before allowing user interaction.
 */
async function checkAIStatus() {
    try {
        const response = await fetch('/status');
        const data = await response.json();
        
        if (data.status === 'active') {
            updateStatusIndicator(true, 'AI Ready - Ask me about artificial intelligence!');
            console.log('🤖 AI Backend is ready:', data);
        } else {
            updateStatusIndicator(false, 'AI is starting up...');
        }
    } catch (error) {
        console.error('❌ Error checking AI status:', error);
        updateStatusIndicator(false, 'AI connection error - please refresh the page');
    }
}

/**
 * Update the status display to show Gemini AI is active
 */
function updateGeminiStatus() {
    const statusElement = document.getElementById('statusText');
    if (statusElement) {
        statusElement.textContent = 'Gemini AI Ready - Ask me about artificial intelligence!';
    }
}

/**
 * Send a message to the AI chatbot
 * 
 * Educational Process:
 * 1. Validate and prepare the user's message
 * 2. Show the message in the chat interface
 * 3. Send the message to the AI backend via HTTP request
 * 4. Display the AI's response and explanation
 * 5. Handle any errors that might occur
 * 
 * This demonstrates the complete communication cycle between user and AI.
 */
async function sendMessage() {
    // Get the user's message from the input field
    const messageInput = document.getElementById('messageInput');
    const userMessage = messageInput.value.trim();
    
    // Validate the message
    if (!userMessage) {
        showTemporaryError('Please enter a message before sending.');
        messageInput.focus();
        return;
    }
    
    if (isProcessing) {
        showTemporaryError('Please wait for the AI to respond to your previous message.');
        return;
    }
    
    console.log('📤 Sending message to AI:', userMessage);
    
    // Clear the input and prepare for processing
    messageInput.value = '';
    updateCharacterCount();
    setProcessingState(true);
    
    // Add user message to chat
    addMessageToChat('user', userMessage);
    
    // Scroll to bottom to show new message
    scrollToBottom();
    
    try {
        // Send message to AI backend
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: userMessage })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const aiResponse = await response.json();
        console.log('🤖 AI Response received:', aiResponse);
        
        // Add AI response to chat
        addMessageToChat('ai', aiResponse.response, aiResponse);
        
        // Store the explanation for the explanation panel
        storeAIExplanation(userMessage, aiResponse);
        
    } catch (error) {
        console.error('❌ Error communicating with AI:', error);
        
        // Show error message in chat
        const errorMessage = "Sorry, I'm having trouble processing your message right now. This could be due to a network issue or the AI service being temporarily unavailable. Please try again in a moment.";
        addMessageToChat('ai', errorMessage, {
            explanation: "This error demonstrates how AI systems handle unexpected situations. In a real-world application, we'd implement retry logic and better error recovery.",
            pattern_used: 'error_handling',
            confidence: 0.0
        });
    } finally {
        // Reset processing state
        setProcessingState(false);
        messageInput.focus();
        scrollToBottom();
    }
}

/**
 * Add a message to the chat interface
 * 
 * Educational Purpose: This shows how dynamic content is added to web pages
 * and how we can create rich, interactive user interfaces.
 * 
 * @param {string} sender - 'user' or 'ai'
 * @param {string} message - The message text
 * @param {object} aiData - Additional AI data (for AI messages)
 */
function addMessageToChat(sender, message, aiData = null) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    // Determine avatar and sender name
    const avatar = sender === 'user' ? '👤' : '🤖';
    const senderName = sender === 'user' ? 'You' : 'MiniMind AI';
    
    // Create message HTML structure
    messageDiv.innerHTML = `
        <div class="message-avatar">${avatar}</div>
        <div class="message-content">
            <div class="message-header">
                <span class="sender">${senderName}</span>
                <span class="timestamp">${getCurrentTime()}</span>
            </div>
            <div class="message-text">${formatMessage(message)}</div>
            ${aiData ? createAIMetadata(aiData) : ''}
        </div>
    `;
    
    // Add click listener for AI explanations
    if (aiData && aiData.explanation) {
        messageDiv.addEventListener('click', () => showAIExplanation(aiData));
        messageDiv.style.cursor = 'pointer';
        messageDiv.title = 'Click to see how the AI processed this message';
    }
    
    chatMessages.appendChild(messageDiv);
    
    // Add to message history
    messageHistory.push({
        sender,
        message,
        timestamp: new Date(),
        aiData
    });
    
    console.log(`💬 Added ${sender} message to chat`);
}

/**
 * Format message text for display
 * 
 * Educational Note: This shows how to safely display user content
 * and format text for better readability.
 */
function formatMessage(text) {
    // Basic HTML escaping for security
    const escaped = text
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
    
    // Convert line breaks to HTML
    return escaped.replace(/\n/g, '<br>');
}

/**
 * Create AI metadata display for educational transparency
 * 
 * Educational Purpose: This shows users how the AI processed their message,
 * making the AI's decision-making process transparent and educational.
 */
function createAIMetadata(aiData) {
    const confidence = aiData.confidence || 0;
    const confidenceClass = confidence > 0.8 ? 'high' : confidence > 0.5 ? 'medium' : 'low';
    
    return `
        <div class="ai-metadata" style="margin-top: 10px; padding: 10px; background: rgba(102, 126, 234, 0.1); border-radius: 8px; font-size: 0.85rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 5px;">
                <span><strong>🧠 AI Process:</strong> ${aiData.pattern_used || 'unknown'}</span>
                <span class="confidence-${confidenceClass}"><strong>📊 Confidence:</strong> ${Math.round(confidence * 100)}%</span>
            </div>
            ${aiData.ai_mode ? 
                `<div style="margin-bottom: 4px;"><strong>🤖 AI Mode:</strong> ${aiData.ai_mode.toUpperCase()}</div>` : ''}
            ${aiData.ai_model ? 
                `<div style="margin-bottom: 4px;"><strong>🎯 Model:</strong> ${aiData.ai_model}</div>` : ''}
            ${aiData.matched_keywords && aiData.matched_keywords.length > 0 ? 
                `<div style="margin-bottom: 4px;"><strong>🔍 Keywords:</strong> ${aiData.matched_keywords.join(', ')}</div>` : ''}
            ${aiData.context_applied && aiData.context_applied !== 'none' ? 
                `<div style="margin-bottom: 4px;"><strong>🔄 Context:</strong> ${aiData.context_applied.replace(/_/g, ' ')}</div>` : ''}
            ${aiData.category ? 
                `<div style="margin-bottom: 4px;"><strong>📂 Category:</strong> ${aiData.category}</div>` : ''}
            <div style="margin-top: 8px; font-style: italic; color: #666;">
                💡 Click this message to see detailed AI explanation
            </div>
        </div>
    `;
}

/**
 * Store AI explanation for later display
 * 
 * Educational Purpose: This maintains a record of how the AI processed
 * each message, which can be reviewed for learning purposes.
 */
function storeAIExplanation(userMessage, aiResponse) {
    aiExplanations.push({
        userMessage,
        aiResponse,
        timestamp: new Date()
    });
    
    // Keep only the last 20 explanations to manage memory
    if (aiExplanations.length > 20) {
        aiExplanations.shift();
    }
}

/**
 * Show detailed AI explanation in a modal
 * 
 * Educational Value: This provides transparency into AI decision-making,
 * helping users understand how the AI processes and responds to messages.
 */
function showAIExplanation(aiData) {
    const panel = document.getElementById('explanationPanel');
    const content = document.getElementById('explanationContent');
    
    // Create detailed explanation content
    content.innerHTML = `
        <div class="explanation-item">
            <h4>🤖 AI Response Process</h4>
            <p>${aiData.explanation || 'No detailed explanation available.'}</p>
        </div>
        
        <div class="explanation-item">
            <h4>📊 Confidence Analysis</h4>
            <p><strong>Confidence Score:</strong> ${Math.round((aiData.confidence || 0) * 100)}%</p>
            <p><strong>Pattern Used:</strong> ${aiData.pattern_used || 'unknown'}</p>
            <p><strong>Category:</strong> ${aiData.category || 'general'}</p>
        </div>
        
        ${aiData.matched_keywords && aiData.matched_keywords.length > 0 ? `
            <div class="explanation-item">
                <h4>🔍 Keyword Matching</h4>
                <p><strong>Detected Keywords:</strong> ${aiData.matched_keywords.join(', ')}</p>
                <p>These keywords helped the AI understand what you were asking about.</p>
            </div>
        ` : ''}
        
        ${aiData.learning_tip ? `
            <div class="explanation-item">
                <h4>💡 Learning Tip</h4>
                <p>${aiData.learning_tip}</p>
            </div>
        ` : ''}
    `;
    
    // Show the panel
    panel.classList.add('active');
    
    console.log('🔍 Showing AI explanation panel');
}

/**
 * Close the AI explanation panel
 */
function closeExplanation() {
    const panel = document.getElementById('explanationPanel');
    panel.classList.remove('active');
}

/**
 * Send a suggested question to the AI
 * 
 * Educational Purpose: This demonstrates how UI elements can trigger
 * the same actions as manual user input, showing code reusability.
 */
function sendSuggestion(suggestion) {
    const messageInput = document.getElementById('messageInput');
    messageInput.value = suggestion;
    messageInput.focus();
    
    // Automatically send the suggestion
    setTimeout(() => {
        sendMessage();
    }, 100);
    
    console.log('💡 Sent suggestion:', suggestion);
}

/**
 * Toggle the info panel visibility
 * 
 * Educational Purpose: Shows how to create interactive UI elements
 * that enhance user experience and provide additional context.
 */
function toggleInfo() {
    const content = document.getElementById('infoContent');
    const button = document.querySelector('.toggle-info');
    
    if (content.classList.contains('expanded')) {
        content.classList.remove('expanded');
        button.textContent = 'Show Details';
    } else {
        content.classList.add('expanded');
        button.textContent = 'Hide Details';
    }
}

/**
 * Update the character count display
 * 
 * Educational Purpose: Provides real-time feedback to users about
 * input limitations, demonstrating responsive UI design.
 */
function updateCharacterCount() {
    const messageInput = document.getElementById('messageInput');
    const counter = document.querySelector('.character-count');
    const currentLength = messageInput.value.length;
    const maxLength = 500;
    
    counter.textContent = `${currentLength}/${maxLength}`;
    
    // Change color as user approaches limit
    if (currentLength > maxLength * 0.9) {
        counter.style.color = '#ff6b6b';
    } else if (currentLength > maxLength * 0.7) {
        counter.style.color = '#ffa500';
    } else {
        counter.style.color = '#666';
    }
}

/**
 * Update the AI status indicator
 * 
 * Educational Purpose: Provides visual feedback about the AI system's
 * availability, which is important for user experience.
 */
function updateStatusIndicator(isActive, message) {
    const statusDot = document.querySelector('.status-dot');
    const statusText = statusDot.nextElementSibling;
    
    if (isActive) {
        statusDot.classList.add('active');
        statusText.textContent = message;
    } else {
        statusDot.classList.remove('active');
        statusText.textContent = message;
    }
}

/**
 * Set the processing state of the application
 * 
 * Educational Purpose: Shows how to provide user feedback during
 * asynchronous operations and prevent multiple simultaneous requests.
 */
function setProcessingState(processing) {
    isProcessing = processing;
    const sendButton = document.getElementById('sendButton');
    const messageInput = document.getElementById('messageInput');
    const loadingOverlay = document.getElementById('loadingOverlay');
    
    if (processing) {
        sendButton.disabled = true;
        sendButton.innerHTML = '<span class="send-icon">⏳</span>Processing...';
        messageInput.disabled = true;
        loadingOverlay.classList.add('active');
    } else {
        sendButton.disabled = false;
        sendButton.innerHTML = '<span class="send-icon">📤</span>Send';
        messageInput.disabled = false;
        loadingOverlay.classList.remove('active');
    }
}

/**
 * Show a temporary error message
 * 
 * Educational Purpose: Demonstrates user-friendly error handling
 * and how to provide helpful feedback when things go wrong.
 */
function showTemporaryError(message) {
    // Create temporary error display
    const errorDiv = document.createElement('div');
    errorDiv.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: #ff6b6b;
        color: white;
        padding: 12px 20px;
        border-radius: 8px;
        z-index: 1000;
        box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3);
        animation: fadeIn 0.3s ease;
    `;
    errorDiv.textContent = message;
    
    document.body.appendChild(errorDiv);
    
    // Remove after 3 seconds
    setTimeout(() => {
        errorDiv.style.animation = 'fadeOut 0.3s ease forwards';
        setTimeout(() => {
            document.body.removeChild(errorDiv);
        }, 300);
    }, 3000);
}

/**
 * Scroll to the bottom of the chat messages
 * 
 * Educational Purpose: Shows how to automatically manage scroll position
 * to ensure users always see the latest messages.
 */
function scrollToBottom() {
    const chatMessages = document.getElementById('chatMessages');
    setTimeout(() => {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }, 100);
}

/**
 * Get current time formatted for display
 * 
 * Educational Purpose: Shows basic date/time formatting in JavaScript.
 */
function getCurrentTime() {
    const now = new Date();
    return now.toLocaleTimeString('en-US', { 
        hour: '2-digit', 
        minute: '2-digit',
        hour12: true
    });
}

/**
 * Handle window resize for responsive design
 * 
 * Educational Purpose: Demonstrates responsive design considerations
 * and how to adjust UI elements based on screen size.
 */
function handleResize() {
    // Adjust chat height on mobile devices
    if (window.innerWidth <= 768) {
        const chatContainer = document.querySelector('.chat-container');
        const header = document.querySelector('.header');
        const availableHeight = window.innerHeight - header.offsetHeight - 100;
        chatContainer.style.maxHeight = `${availableHeight}px`;
    }
}

/**
 * Export functions for potential testing or external use
 * 
 * Educational Note: This pattern allows other scripts to use these functions
 * and enables easier testing of the application logic.
 */
window.MiniMindAI = {
    sendMessage,
    sendSuggestion,
    toggleInfo,
    showAIExplanation,
    closeExplanation,
    messageHistory,
    aiExplanations
};

// Add some helpful console messages for developers
console.log('🎓 MiniMind AI Educational Chatbot Loaded!');
console.log('💻 This is an educational project for the AI4GOOD initiative');
console.log('🔍 Check window.MiniMindAI for available functions');
console.log('📚 Ask the AI about artificial intelligence, machine learning, and programming!');
