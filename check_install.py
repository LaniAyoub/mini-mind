import sys
try:
    import google.generativeai
    print("SUCCESS: google-generativeai installed")
except ImportError:
    print("FAILURE: google-generativeai NOT installed")
