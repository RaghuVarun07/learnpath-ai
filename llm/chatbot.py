import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class CareerChatbot:
    def __init__(self, user_skills=None, target_role=None):
        self.user_skills = user_skills or []
        self.target_role = target_role or "Data Scientist"
        self.chat_history = []
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.system_prompt = f"""You are LearnPath AI - a friendly career advisor chatbot.
User context:
- Current skills: {', '.join(self.user_skills) if self.user_skills else 'Beginner'}
- Target role: {self.target_role}
Be helpful, encouraging and specific. Keep responses concise and actionable."""

    def send_message(self, user_message):
        """Send message and get response"""
        self.chat_history.append({
            "role": "user",
            "content": user_message
        })
        messages = [{"role": "system", "content": self.system_prompt}] + self.chat_history
        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=500
        )
        reply = response.choices[0].message.content
        self.chat_history.append({
            "role": "assistant",
            "content": reply
        })
        return reply

    def clear_history(self):
        """Clear chat history"""
        self.chat_history = []

if __name__ == "__main__":
    bot = CareerChatbot(
        user_skills=["python", "pandas", "sql"],
        target_role="Data Analyst"
    )
    response = bot.send_message("How long will it take me to become a Data Analyst?")
    print(f"Bot: {response}")