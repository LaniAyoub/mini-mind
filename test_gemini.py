#!/usr/bin/env python3
"""
Gemini API Test Script
====================
This script tests if your Gemini API key works correctly.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_gemini_api():
    """Test Gemini API connection and functionality."""
    
    print("🔍 Testing Gemini API Configuration...")
    print("-" * 50)
    
    # Check if the API key is set
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key or api_key == 'your_gemini_api_key_here':
        print("❌ API Key not configured properly")
        print("   Please set GEMINI_API_KEY in your .env file")
        return False
    
    print(f"✅ API Key found: {api_key[:10]}...{api_key[-10:]}")
    
    # Test import
    try:
        import google.generativeai as genai
        print("✅ google.generativeai package imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import google.generativeai: {e}")
        print("   Run: pip install google-generativeai")
        return False
    
    # Configure API
    try:
        genai.configure(api_key=api_key)
        print("✅ API configured successfully")
    except Exception as e:
        print(f"❌ Failed to configure API: {e}")
        return False
    
    # List available models
    try:
        print("\n🔍 Available Gemini models:")
        models = genai.list_models()
        available_models = []
        
        for model in models:
            if 'generateContent' in model.supported_generation_methods:
                available_models.append(model.name)
                print(f"   ✅ {model.name}")
        
        if not available_models:
            print("   ❌ No models found that support generateContent")
            return False
            
    except Exception as e:
        print(f"❌ Failed to list models: {e}")
        return False
    
    # Test model initialization and generation
    try:
        print(f"\n🧪 Testing model: {available_models[0]}")
        model = genai.GenerativeModel(available_models[0])
        
        response = model.generate_content("Say hello in one word")
        print(f"✅ Model test successful!")
        print(f"   Response: {response.text.strip()}")
        
        return True
        
    except Exception as e:
        print(f"❌ Model test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_gemini_api()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 Gemini API is working correctly!")
        print("   Your MiniMind chatbot should be able to use Gemini AI")
    else:
        print("❌ Gemini API has issues")
        print("   Check the errors above and fix the configuration")
    print("=" * 50)
