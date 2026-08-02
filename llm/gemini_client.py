import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def get_groq_client():
    """Initialize Groq API client"""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("❌ GROQ_API_KEY not found in .env file!")
    client = Groq(api_key=api_key)
    return client

def generate_response(prompt, max_tokens=2000):
    """Generate response from Groq (Llama 3)"""
    client = get_groq_client()
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=max_tokens
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    response = generate_response("Say hello and introduce yourself in one line!")
    print(f"Groq says: {response}")