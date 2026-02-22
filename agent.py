from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def call_llm(messages):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    return response.choices[0].message.content

SYSTEM_PROMPT = """
You are an AI assistant that answers company-related questions.
If you don't know the answer, say clearly you don't know.
Always give structured answers.
"""