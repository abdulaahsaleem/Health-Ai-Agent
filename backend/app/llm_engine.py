import groq
from .config import Config # Aapki config.py se data uthayega
from .prompts.system_prompts import HEALTH_AGENT_PROMPT # Aapki system_prompts.py se

# Ab aapko manually .env load karne ki zaroorat nahi, Config class sab kar rahi hai
client = groq.Groq(api_key=Config.GROQ_API_KEY)

def get_ai_response(user_input):
    try:
        completion = client.chat.completions.create(
            model=Config.MODEL_NAME,
            messages=[
                {"role": "system", "content": HEALTH_AGENT_PROMPT},
                {"role": "user", "content": user_input}
            ],
            temperature=Config.TEMPERATURE,
            max_tokens=Config.MAX_TOKENS,
            stream=False
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}. Please check your Config and API Key."