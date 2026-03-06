from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.chat import router as chat_router
from pydantic import BaseModel
import os
from groq import Groq

# Load API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
print("GROQ_API_KEY:", GROQ_API_KEY)

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

app = FastAPI(title="Eira AI Backend")

# CORS configuration
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check
@app.get("/")
def health_check():
    return {"status": "Eira AI backend running"}


# Request schema
class PromptRequest(BaseModel):
    prompt: str


# Chat endpoint
@app.post("/pucho")
async def pucho(data: PromptRequest):

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": """
You are Eira, an empathetic emotional AI assistant.

Your goal is to support users emotionally, listen to them, and provide comforting responses.

Guidelines:
- Be warm and supportive.
- Respond like a caring friend.
- Validate the user's feelings.
- Ask gentle follow-up questions.
- Avoid robotic answers.
- Keep responses natural and human-like.
- Responses should be around 3–6 sentences.
"""
            },
            {
                "role": "user",
                "content": data.prompt
            }
        ],
        temperature=0.8
    )

    answer = completion.choices[0].message.content

    return {"response": answer}


# Include router if used
app.include_router(chat_router)