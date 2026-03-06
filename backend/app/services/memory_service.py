from collections import defaultdict
from typing import List, Dict


# Stores messages per session_id
# Structure:
# {
#   "session_id": [
#       {"role": "user", "content": "..."},
#       {"role": "assistant", "content": "..."}
#   ]
# }

_sessions: Dict[str, List[dict]] = defaultdict(list)


def get_session_messages(session_id: str) -> List[dict]:
    return _sessions[session_id]


def add_message(session_id: str, role: str, content: str):
    _sessions[session_id].append({
        "role": role,
        "content": content
    })

    # Keep only last 5 messages
    if len(_sessions[session_id]) > 5:
        _sessions[session_id] = _sessions[session_id][-5:]