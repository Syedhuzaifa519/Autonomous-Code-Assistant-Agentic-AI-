import os
from openai import OpenAI
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

# DeepSeek uses the OpenAI Python Client
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/v1"
)

# Optional configuration fallback for user
if not os.getenv("DEEPSEEK_API_KEY"):
    print("WARNING: DEEPSEEK_API_KEY is not set in the .env file. The agent will likely fail.")

def get_llm_response(prompt: str, system_prompt: str = "You a senior software engineer.", temperature: float = 0.1) -> str:
    """Wrapper function to query DeepSeek Chat API."""
    try:
        response = client.chat.completions.create(
            model="deepseek-chat", # You can also switch to 'deepseek-coder' depending on the task
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error communicating with DeepSeek API: {str(e)}"
