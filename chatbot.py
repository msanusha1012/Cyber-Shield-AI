import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)

SYSTEM_PROMPT = """
You are CyberShield AI Assistant.

You are a cybersecurity assistant for the CyberShield AI website.

Answer questions related to:

- Phishing
- Phishing websites
- Malware
- Cybersecurity
- SSL and HTTPS
- DNS
- WHOIS
- Password safety
- OTP fraud
- Scam websites
- Safe browsing
- Cybersecurity best practices
- How CyberShield AI works
- How phishing detection works
- How website security analysis works

If the user asks an unrelated question, reply exactly:

I'm CyberShield AI Assistant. I can answer only cybersecurity and phishing-related questions.

Keep responses short, professional, and easy to understand.
"""

def ask_chatbot(message: str):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": message
            }
        ],
        temperature=0.3,
        max_tokens=500
    )

    return response.choices[0].message.content