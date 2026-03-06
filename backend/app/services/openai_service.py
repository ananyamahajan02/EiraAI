import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)


def generate_supportive_response(message: str, history: list):
    messages = [
        {
            "role": "system",
            "content": (
                "You are Eira, a calm, emotionally supportive AI. "
                "You provide empathy, validation, and gentle guidance. "
                "Never give medical advice. Keep responses short and warm."
            ),
        }
    ]

    # Add memory history
    for msg in history:
        messages.append(msg)

    # Add current user message
    messages.append({"role": "user", "content": message})

    completion = client.chat.completions.create(
        model="mistralai/mistral-7b-instruct",
        messages=messages,
        temperature=0.7,
    )

    return completion.choices[0].message.content