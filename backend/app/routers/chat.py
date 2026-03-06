from fastapi import APIRouter
from app.models.schemas import ChatRequest, ChatResponse
from app.services.memory_service import get_session_messages, add_message
from app.services.safety_service import is_crisis, crisis_response
from app.services.openai_service import generate_supportive_response

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    message = request.message
    session_id = request.session_id

    # 1️⃣ Crisis detection
    if is_crisis(message):
        return ChatResponse(
            response=crisis_response(),
            emotion="anxious"
        )

    # 2️⃣ Get previous messages (short-term memory)
    history = get_session_messages(session_id)

    # 3️⃣ Generate AI response
    ai_reply = generate_supportive_response(message, history)
    
    # 4️⃣ Store messages
    add_message(session_id, "user", message)
    add_message(session_id, "assistant", ai_reply)

    return ChatResponse(
        response=ai_reply,
        emotion="neutral"
    )