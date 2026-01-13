"""
🧪 Test Flashcard Generation
Run this to test if API and flashcard generation is working.

Usage:
    python test_flashcard.py
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

print("\n" + "=" * 60)
print("🧪 FLASHCARD GENERATION TEST")
print("=" * 60)

# Check API key
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("\n❌ GROQ_API_KEY not found!")
    print("   Make sure .env file exists with: GROQ_API_KEY=your_key")
    exit(1)

print(f"\n✅ API Key loaded: {api_key[:20]}...")

# Test content
test_content = """
Photosynthesis is the process by which plants convert light energy into chemical energy. 
It occurs in the chloroplasts, specifically using chlorophyll to capture light. 
The process produces glucose and oxygen from carbon dioxide and water.
"""

print("\n📝 Test Content:")
print("-" * 60)
print(test_content.strip())
print("-" * 60)

print("\n⏳ Generating flashcards... (please wait)")

try:
    from groq import Groq
    
    client = Groq(api_key=api_key)
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system", 
                "content": "You are an expert educational content creator. Generate flashcards. Respond with ONLY valid JSON."
            },
            {
                "role": "user", 
                "content": f"""Create 3 flashcards from this content:

{test_content}

Return ONLY this JSON format:
{{"flashcards": [{{"question": "Question?", "answer": "Answer"}}]}}"""
            }
        ],
        temperature=0.7,
        max_tokens=1024
    )
    
    result = response.choices[0].message.content
    
    print("\n✅ API RESPONSE RECEIVED!")
    print("=" * 60)
    print(result)
    print("=" * 60)
    
    print("\n🎉 SUCCESS! Flashcard generation is working!")
    print("\n✅ You can now run: streamlit run app.py")
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\nPossible issues:")
    print("1. Invalid API key")
    print("2. No internet connection")
    print("3. Groq service is down")
