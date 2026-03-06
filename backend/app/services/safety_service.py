CRISIS_KEYWORDS = [
    "suicide",
    "kill myself",
    "end my life",
    "self harm",
    "die"
]


def is_crisis(message: str) -> bool:
    message_lower = message.lower()
    return any(keyword in message_lower for keyword in CRISIS_KEYWORDS)


def crisis_response() -> str:
    return (
        "I'm really sorry you're feeling this way. "
        "I’m not equipped to handle crisis situations, "
        "but you deserve immediate support. "
        "Please contact your local emergency number "
        "or a suicide prevention hotline right away."
    )