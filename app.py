"""
MiniMind AI Prototype - Main Flask Application
==============================================

This is the main web server for the MiniMind educational chatbot.
It demonstrates how a simple AI web application works.

Educational Purpose:
- Shows how web servers handle requests
- Demonstrates API endpoints for AI communication
- Illustrates real-time chat functionality
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import logging
import os
from dotenv import load_dotenv
from ai.chatbot import MiniMindBot

# Load environment variables from .env file
load_dotenv(override=True)

# Initialize Flask application
app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing for frontend communication

# Set up logging for educational purposes
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize our AI chatbot
chatbot = MiniMindBot()


@app.route('/')
def home():
    """
    Main route that serves the chat interface.
    
    Educational Note: This is where users first land when they visit our AI app.
    """
    logger.info("User accessed the main chat interface")
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """
    API endpoint that handles chat messages from users.
    
    Educational Process:
    1. Receive user message from frontend
    2. Process message through AI chatbot
    3. Generate response with explanation
    4. Return structured JSON response
    
    This demonstrates how AI applications communicate between frontend and backend.
    """
    try:
        # Get user message from the request
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        # Log for educational transparency
        logger.info(f"Processing user message: {user_message[:50]}...")
        
        # Validate input
        if not user_message:
            return jsonify({
                'error': 'Please enter a message',
                'explanation': 'The AI needs some input to process and respond to.'
            }), 400
        
        # Process message through our AI chatbot
        ai_response = chatbot.process_message(user_message)
        
        # Log the AI decision process
        logger.info(f"AI generated response using pattern: {ai_response.get('pattern_used', 'default')}")
        
        # Return structured response
        return jsonify({
            'response': ai_response['response'],
            'explanation': ai_response['explanation'],
            'pattern_used': ai_response['pattern_used'],
            'confidence': ai_response['confidence'],
            'learning_tip': ai_response.get('learning_tip', '')
        })
        
    except Exception as e:
        # Handle errors gracefully and educationally
        logger.error(f"Error processing chat message: {str(e)}")
        return jsonify({
            'error': 'Sorry, I encountered an error while processing your message.',
            'explanation': 'This shows how real AI systems handle unexpected situations and errors.',
            'technical_details': str(e) if app.debug else 'Enable debug mode to see technical details.'
        }), 500

@app.route('/status')
def status():
    """
    Health check endpoint to verify the Gemini AI system is running.
    
    Educational Purpose: Shows how to monitor AI systems and check their status.
    """
    ai_status = chatbot.get_ai_status()
    
    return jsonify({
        'status': 'active',
        'message': 'MiniMind AI is ready to chat with Gemini AI!',
        'chatbot_ready': True,
        'ai_mode': 'gemini',
        'conversation_exchanges': ai_status['conversation_length'],
        'gemini_integration': ai_status['gemini_integration']
    })

@app.route('/help')
def help():
    """
    Provides information about how to interact with the Gemini AI.
    
    Educational Value: Shows users what they can learn from the AI.
    """
    return jsonify({
        'sample_questions': [
            "What is artificial intelligence?",
            "How do you understand my questions?",
            "Explain machine learning to me",
            "What's the difference between AI and ML?",
            "How do chatbots work?",
            "What is deep learning?",
            "Tell me about computer vision",
            "What is data science?",
            "How can I start an AI career?"
        ],
        'features': [
            "Ask questions about AI and technology",
            "Get advanced AI responses powered by Google Gemini",
            "Discover different AI concepts interactively",
            "Learn from state-of-the-art language model responses"
        ],
        'ai_status': chatbot.get_ai_status()
    })

if __name__ == '__main__':
    """
    Start the development server.
    
    Educational Note: This runs our AI application locally so students can experiment.
    In production, we'd use a more robust server like Gunicorn.
    """
    print("\n🧠 MiniMind AI Prototype Starting...")
    print("📚 Educational AI Chatbot for AI4GOOD")
    print("🌐 Visit: http://localhost:5000")
    print("❓ Type questions to learn about AI!\n")
    
    # Run in debug mode for educational purposes (shows detailed error messages)
    app.run(debug=True, host='0.0.0.0', port=5000)
