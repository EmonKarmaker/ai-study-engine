"""
🔍 Test Groq API Connection
"""

import os
from pathlib import Path

print("\n" + "=" * 50)
print("🔍 GROQ API TEST")
print("=" * 50)

# Load .env
from dotenv import load_dotenv
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("\n❌ No API key found!")
    print("Create .env file with:")
    print("GROQ_API_KEY=your_key_here")
    exit(1)

print(f"\n✅ API Key: {api_key[:25]}...")
print(f"   Length: {len(api_key)} chars")

# Test API
print("\n⏳ Testing API connection...")

try:
    from groq import Groq
    
    client = Groq(api_key=api_key)
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": "Say hello in JSON format: {\"message\": \"hello\"}"}
        ],
        temperature=0.1,
        max_tokens=100
    )
    
    result = response.choices[0].message.content
    
    print(f"\n✅ API Response:")
    print("-" * 50)
    print(result)
    print("-" * 50)
    
    if result and len(result) > 0 and not result.startswith("A0P"):
        print("\n🎉 SUCCESS! API is working!")
    else:
        print("\n⚠️ Response looks corrupted")
        print("Try a different API key")
        
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\nPossible issues:")
    print("1. Invalid API key")
    print("2. No internet connection") 
    print("3. API rate limit exceeded")
    print("\n👉 Get new key at: https://console.groq.com/")
