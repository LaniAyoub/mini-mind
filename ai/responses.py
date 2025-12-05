"""
Response Templates for MiniMind Chatbot
======================================

This module contains response templates and educational content for the MiniMind AI chatbot.
It demonstrates how AI systems organize and select from knowledge bases.

Educational Purpose:
- Shows how AI systems store knowledge
- Demonstrates response variation and personalization
- Illustrates content organization in AI applications
"""

import random
from typing import Dict, List

class ResponseTemplates:
    """
    Manages response templates and educational content for the MiniMind chatbot.
    
    Educational Concept: This represents the AI's "knowledge base" - 
    organized information that the AI can draw from to answer questions.
    """
    
    def __init__(self):
        """Initialize response templates with educational AI content."""
        self.responses = self._build_response_templates()
        self.learning_tips = self._build_learning_tips()
    
    def _build_response_templates(self) -> Dict[str, List[str]]:
        """
        Build comprehensive response templates for different AI topics.
        
        Educational Note: Multiple responses for each topic help make the AI 
        feel more natural and provide varied learning experiences.
        
        Returns:
            Dict mapping pattern IDs to lists of possible responses
        """
        return {
            # AI Fundamentals
            'ai_definition': [
                "🧠 Artificial Intelligence (AI) is technology that enables machines to perform tasks that typically require human intelligence, like understanding language, recognizing images, or making decisions. Think of it as giving computers the ability to 'think' and learn!",
                
                "🤖 AI is the science of making machines smart! It's about creating computer programs that can solve problems, learn from experience, and make decisions - just like humans do, but in their own digital way.",
                
                "💡 Imagine teaching a computer to recognize your voice, recommend movies you'd like, or even drive a car safely. That's AI! It's technology that mimics human intelligence to solve real-world problems."
            ],
            
            'machine_learning': [
                "📚 Machine Learning is a type of AI where computers learn patterns from data, just like how you learn to recognize faces or predict weather! Instead of programming every rule, we show the computer examples and let it figure out the patterns.",
                
                "🎯 Think of Machine Learning like teaching a computer to recognize cats in photos. Instead of describing every detail of a cat, we show it thousands of cat pictures until it learns to spot cats on its own!",
                
                "🔄 Machine Learning is like giving a computer the ability to improve at tasks through practice. The more data it sees, the better it gets - similar to how you get better at a video game the more you play!"
            ],
            
            'deep_learning': [
                "🧬 Deep Learning uses artificial neural networks inspired by how our brains work! It has layers of connected 'neurons' that process information step by step, allowing computers to understand complex patterns in images, speech, and text.",
                
                "🌊 Imagine a network of artificial brain cells working together to understand information. That's Deep Learning! It's especially good at recognizing faces, understanding speech, and even creating art.",
                
                "🚀 Deep Learning is like giving a computer a simplified version of a brain. It has many layers of processing units that work together to solve complex problems, from translating languages to identifying diseases in medical scans."
            ],
            
            # Enhanced AI Knowledge Areas
            'data_science': [
                "📊 Data Science is like being a detective with numbers! It combines statistics, programming, and domain expertise to extract insights from data. Data scientists collect, clean, analyze, and interpret data to solve real-world problems and make predictions.",
                
                "🔍 Think of Data Science as turning raw data into actionable knowledge! It involves collecting massive amounts of information, cleaning it up, finding patterns, and using those patterns to make smart decisions or predictions about the future.",
                
                "🧮 Data Science is the art and science of making data tell stories! It uses mathematical techniques, programming tools like Python and R, and visualization to uncover hidden insights that can transform businesses and solve complex problems."
            ],
            
            'computer_vision': [
                "👁️ Computer Vision teaches machines to 'see' and understand images and videos! It's like giving computers eyes and a brain to recognize objects, faces, text, and even understand what's happening in visual scenes.",
                
                "📸 Imagine teaching a computer to recognize your pet in photos, read street signs, or detect diseases in medical scans. That's Computer Vision! It combines AI with image processing to make machines visually intelligent.",
                
                "🎯 Computer Vision is behind many technologies you use daily - photo tagging on social media, autonomous vehicles, medical imaging, and even those fun Instagram filters! It's AI that processes and understands visual information."
            ],
            
            'natural_language': [
                "💬 Natural Language Processing (NLP) teaches computers to understand and work with human language! It's how chatbots like me understand your questions and how translation apps convert text between languages.",
                
                "📝 NLP is like teaching computers to read, write, and understand human language the way we do! It involves analyzing text, understanding grammar and meaning, and generating human-like responses.",
                
                "🗣️ Think of NLP as the bridge between human communication and computers! It powers voice assistants, automatic translation, sentiment analysis in social media, and smart text processing in many applications."
            ],
            
            'ai_limitations': [
                "⚠️ AI has important limitations! Current AI systems can be biased (reflecting biases in training data), lack common sense reasoning, and can't truly understand context the way humans do. They're powerful tools but need human oversight.",
                
                "🤔 AI systems like me have clear boundaries: we can't learn from individual conversations, we may have biased training data, we can't access real-time information, and we sometimes generate confident-sounding but incorrect responses.",
                
                "🎯 Understanding AI limitations is crucial! AI can struggle with edge cases, may perpetuate societal biases, requires massive amounts of data, and lacks the intuitive understanding humans have. That's why AI ethics and transparency are so important!"
            ],
            
            # Enhanced Technology Responses
            'web_development': [
                "🌐 Web Development is creating websites and web applications! Frontend developers work on what users see (HTML, CSS, JavaScript), while backend developers handle servers and databases. Full-stack developers do both!",
                
                "💻 Web Development is like building digital architecture! You design the structure (HTML), make it look beautiful (CSS), add interactivity (JavaScript), and connect it to databases and servers to create dynamic websites.",
                
                "🚀 Modern Web Development uses frameworks like React, Vue, or Angular for frontend, and Node.js, Python Flask/Django, or other technologies for backend. It's about creating fast, responsive, and user-friendly web experiences!"
            ],
            
            # Career and Learning Responses
            'ai_career': [
                "🎓 AI careers are booming! Popular paths include Data Scientist, Machine Learning Engineer, AI Researcher, and AI Product Manager. Start by learning Python, statistics, and machine learning fundamentals. Practice with real projects!",
                
                "💼 To build an AI career: 1) Learn programming (Python/R), 2) Understand statistics and math, 3) Study machine learning algorithms, 4) Work on projects with real data, 5) Build a portfolio, and 6) Stay curious about new developments!",
                
                "🌟 AI offers diverse career paths: technical roles (ML Engineer, Data Scientist), business roles (AI Product Manager), research positions, and AI ethics specialists. The field values both technical skills and domain expertise in specific industries."
            ],
            
            # Enhanced Social Responses
            'goodbye': [
                "👋 Goodbye! Thanks for learning about AI with me today! Remember, the best way to understand AI is to keep asking questions and experimenting. Come back anytime to explore more AI concepts!",
                
                "🌟 See you later! Keep exploring the fascinating world of AI and technology. Remember, every expert was once a beginner - your curiosity is the key to mastering AI concepts!",
                
                "🚀 Farewell for now! Continue your AI learning journey and don't hesitate to experiment with programming and data. The future belongs to those who understand and can work alongside AI!"
            ],
            
            # Help and Support
            'help_request': [
                "🤝 I'm here to help you learn about AI and technology! I can explain AI concepts, show you how I process information, discuss programming, and guide you through understanding artificial intelligence. What would you like to explore?",
                
                "💡 Happy to assist! I specialize in making AI concepts accessible and understandable. Ask me about machine learning, programming, how AI systems work, or any technology topic. I'll explain it in simple terms with examples!",
                
                "🎯 Let me guide you! I can help with: AI fundamentals, machine learning concepts, programming basics, how chatbots work, data science, computer vision, and much more. What specific area interests you most?"
            ],
            
            # Meta AI Questions (How the AI works)
            'how_ai_works': [
                "🔍 Great question! Here's how I work: When you send me a message, I analyze your text for keywords and patterns. I then match what you said to my knowledge base and select the most appropriate response. It's like having a very fast librarian who knows exactly which book has the answer you need!",
                
                "⚡ I process your message in steps: First, I clean up your text and look for important words. Then I compare it to patterns I know about. Finally, I choose the best response based on what I think you're asking about. It's pattern matching with a confidence score!",
                
                "🎯 Think of me as a sophisticated matching system! I have templates for different topics and I try to match your question to the right template. The better the match, the more confident I am in my response. Right now, I'm using rule-based AI - simpler than modern AI but great for learning!"
            ],
            
            'ai_decision': [
                "🧩 I make decisions using confidence scoring! Each possible response gets a score based on how well your keywords match my patterns. The highest score wins! It's like a voting system where different parts of my 'brain' vote for the best answer.",
                
                "📊 My decision process is transparent: I analyze your message, calculate confidence scores for different interpretations, then pick the one I'm most confident about. You can see this process in my explanations - that's educational AI transparency!",
                
                "🎲 I use pattern recognition and weighted scoring. Think of it like a sophisticated game where I get points for matching keywords and concepts in your message. The pattern with the most points becomes my response choice!"
            ],
            
            # Technology and Programming
            'programming': [
                "💻 Programming is like writing instructions for computers in a language they understand! Just like you might write a recipe for cooking, programmers write code to tell computers what to do step by step.",
                
                "🛠️ Coding is the art of problem-solving with technology! Programmers break down complex tasks into simple steps that computers can follow. It's like being a digital architect - you design and build software solutions.",
                
                "🌟 Programming languages like Python and JavaScript are tools for creating amazing things - websites, games, AI systems like me! It's a creative skill that combines logic, creativity, and problem-solving."
            ],
            
            # Social Responses
            'greeting': [
                "👋 Hello! I'm MiniMind, your educational AI companion! I'm here to help you learn about artificial intelligence and technology. What would you like to explore today?",
                
                "🤖 Hi there! Welcome to MiniMind! I love answering questions about AI, machine learning, and how technology works. Ask me anything - I'll explain how I process your questions too!",
                
                "🌟 Hey! Great to meet you! I'm an educational AI chatbot designed to make learning about artificial intelligence fun and interactive. What AI concept would you like to discover?"
            ],
            
            'thanks': [
                "😊 You're very welcome! I love helping people learn about AI and technology. Feel free to ask me more questions - every question helps you understand how AI systems like me work!",
                
                "🎓 Happy to help! Remember, understanding how AI works is becoming increasingly important. Keep asking questions and exploring - that's how we all learn and grow!",
                
                "💡 My pleasure! That's exactly what I was designed for - making AI education accessible and fun. Your curiosity is the best tool for learning about technology!"
            ],
            
            # Default/Fallback Responses
            'default': [
                "🤔 That's an interesting question! While I might not have specific information about that topic, I can tell you how I'm processing your message. I specialize in AI, machine learning, and technology concepts. Could you ask me something about these areas?",
                
                "💭 I'm not quite sure how to respond to that specific question, but I can explain my thought process! As an educational AI, I work best with questions about artificial intelligence, programming, and how technology works. What would you like to learn about AI?",
                
                "🎯 I may not have a perfect answer for that, but this is actually a great learning moment! This shows how AI systems handle uncertainty. I'm designed to teach about AI concepts - try asking me about machine learning, programming, or how I work!"
            ]
        }
    
    def _build_learning_tips(self) -> Dict[str, List[str]]:
        """
        Build learning tips for different AI categories.
        
        Educational Purpose: Provides additional learning value and encourages exploration.
        
        Returns:
            Dict mapping categories to learning tips
        """
        return {
            'ai_basics': [
                "💡 Learning Tip: Try asking me how I understand your questions to see AI decision-making in action!",
                "🔬 Learning Tip: AI is everywhere - from recommendation systems to voice assistants. Can you think of AI you use daily?",
                "📈 Learning Tip: AI systems learn from data. The quality and quantity of data greatly affects how well they perform!",
                "🎯 Learning Tip: Start with simple AI concepts before diving into complex algorithms. Understanding the basics builds a strong foundation!"
            ],
            
            'advanced_ai': [
                "🚀 Learning Tip: Deep learning powers many modern AI breakthroughs like image recognition and language translation!",
                "🧠 Learning Tip: Neural networks are inspired by how biological brains work, but they're much simpler mathematical models.",
                "⚡ Learning Tip: The 'deep' in deep learning refers to having many layers, not necessarily being more intelligent!",
                "🔬 Learning Tip: Computer Vision and NLP are two of the most exciting AI fields with practical applications everywhere!"
            ],
            
            'ai_explanation': [
                "🔍 Learning Tip: Understanding how AI makes decisions helps us use it more effectively and identify potential biases.",
                "📚 Learning Tip: Transparency in AI is crucial - always ask how an AI system works, especially in important decisions.",
                "🎯 Learning Tip: Different AI systems work differently - some use rules (like me), others learn from massive datasets!",
                "💭 Learning Tip: AI limitations are as important to understand as AI capabilities. Both define responsible AI use!"
            ],
            
            'technology': [
                "💻 Learning Tip: Programming and AI go hand in hand. Learning to code helps you understand how AI systems are built!",
                "🛠️ Learning Tip: Start with simple programming concepts before diving into complex AI algorithms.",
                "🌐 Learning Tip: Technology is a tool for solving real-world problems. Think about problems you'd like to solve!",
                "📱 Learning Tip: Modern web development is increasingly incorporating AI features. It's a great career combination!"
            ],
            
            'career': [
                "🎓 Learning Tip: Build projects to showcase your AI skills. Employers value hands-on experience more than just theoretical knowledge!",
                "🚀 Learning Tip: The AI field values continuous learning. Technology evolves quickly, so stay curious and keep updating your skills!",
                "🤝 Learning Tip: Join AI communities, attend meetups, and collaborate on open-source projects to build your network!"
            ],
            
            'support': [
                "🆘 Learning Tip: Don't hesitate to ask for help! The AI community is generally very supportive of newcomers.",
                "📖 Learning Tip: Break complex problems into smaller, manageable pieces. This is how both humans and AI solve problems!",
                "💪 Learning Tip: Practice regularly and be patient with yourself. Understanding AI takes time, but it's incredibly rewarding!"
            ],
            
            'social': [
                "🤝 Learning Tip: AI assistants are designed to be helpful, but remember we're tools created by humans to assist and educate.",
                "🎓 Learning Tip: The best way to learn about AI is through hands-on experimentation and asking lots of questions!",
                "💫 Learning Tip: AI is a rapidly evolving field. Stay curious and keep learning as new developments emerge!"
            ],
            
            'general': [
                "🔄 Learning Tip: When an AI doesn't understand something, it often means the question is outside its training or knowledge area.",
                "🎯 Learning Tip: Try rephrasing your question or asking about related AI concepts to get more helpful responses.",
                "📖 Learning Tip: This interaction shows how AI systems handle unexpected inputs - an important concept in AI development!",
                "🌟 Learning Tip: Every question you ask helps you understand AI better. There are no 'stupid' questions in learning!"
            ]
        }
    
    def get_response(self, pattern_id: str) -> str:
        """
        Get a random response for a given pattern ID.
        
        Educational Note: Using random selection makes the AI feel more natural
        and provides variety in learning experiences.
        
        Args:
            pattern_id (str): ID of the pattern to get response for
            
        Returns:
            str: Selected response text
        """
        if pattern_id in self.responses:
            return random.choice(self.responses[pattern_id])
        else:
            # Fallback to default response
            return random.choice(self.responses['default'])
    
    def get_learning_tip(self, category: str) -> str:
        """
        Get a learning tip for a given category.
        
        Educational Purpose: Provides additional value and encourages further learning.
        
        Args:
            category (str): Category to get learning tip for
            
        Returns:
            str: Educational tip related to the category
        """
        if category in self.learning_tips:
            return random.choice(self.learning_tips[category])
        else:
            return random.choice(self.learning_tips['general'])
    
    def get_all_patterns(self) -> List[str]:
        """Get list of all available response patterns."""
        return list(self.responses.keys())
    
    def get_response_count(self, pattern_id: str) -> int:
        """Get number of available responses for a pattern."""
        return len(self.responses.get(pattern_id, []))
    
    def add_custom_response(self, pattern_id: str, response: str):
        """
        Add a custom response to a pattern.
        
        Educational Purpose: Shows how AI knowledge bases can be extended.
        
        Args:
            pattern_id (str): Pattern to add response to
            response (str): New response text
        """
        if pattern_id in self.responses:
            self.responses[pattern_id].append(response)
        else:
            self.responses[pattern_id] = [response]
