"""Test Groq API connection."""
import os
from dotenv import load_dotenv

load_dotenv()

try:
    from groq import Groq
    
    api_key = os.getenv("GROQ_API_KEY")
    print(f"API Key found: {api_key[:10]}..." if api_key else "No API key found")
    
    client = Groq(api_key=api_key)
    
    print("Sending test request to Groq...")
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Say hello"}],
        temperature=0.3,
        max_tokens=100
    )
    
    print("✅ Success! Groq API is working.")
    print(f"Response: {response.choices[0].message.content}")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nPossible issues:")
    print("1. Network/Firewall blocking Groq API")
    print("2. VPN interfering with connection")
    print("3. Invalid API key")
    print("4. Cloudflare WARP or proxy blocking")
