"""
MiniMind Chatbot - Core AI Logic
================================
Educational chatbot powered by Google Gemini.
"""

import logging
from typing import Dict, List, Any

# Import Gemini integration
try:
    from .gemini_ai import GeminiAI
    GEMINI_INTEGRATION_AVAILABLE = True
except Exception:
    GEMINI_INTEGRATION_AVAILABLE = False

class MiniMindBot:
    def __init__(self):
        self.conversation_history = []
        self.logger = logging.getLogger(__name__)

        # AI Mode always Gemini first
        self.ai_mode = "gemini"

        # Initialize Gemini
        if GEMINI_INTEGRATION_AVAILABLE:
            self.gemini_ai = GeminiAI()
        else:
            self.gemini_ai = None

        print("🤖 MiniMind AI Initialized")

    def process_message(self, user_input: str) -> Dict[str, Any]:

        context = self._analyze_context(user_input)

        # Prefer Gemini AI
        if self.gemini_ai:
            response = self.gemini_ai.generate_educational_response(user_input, context)
        else:
            response = {
                "response": "Gemini AI module missing.",
                "explanation": "The backend could not load the Gemini AI integration.",
                "pattern_used": "error",
                "confidence": 0.0,
            }

        self._save_exchange(user_input, response)
        return response

    def _analyze_context(self, text: str) -> Dict[str, Any]:
        return {
            "conversation_length": len(self.conversation_history),
            "recent_topics": [
                h["pattern_used"] for h in self.conversation_history[-3:]
            ],
        }

    def _save_exchange(self, user_input: str, response: Dict[str, Any]):
        self.conversation_history.append({
            "user_input": user_input,
            "ai_response": response["response"],
            "pattern_used": response.get("pattern_used", "gemini_ai")
        })

        if len(self.conversation_history) > 10:
            self.conversation_history.pop(0)

    def get_ai_status(self):
        return {
            "ai_mode": "gemini",
            "conversation_length": len(self.conversation_history),
            "gemini_integration": (
                self.gemini_ai.get_status() if self.gemini_ai else {"available": False}
            )
        }
