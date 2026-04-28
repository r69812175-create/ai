"""
Chat history storage using MongoDB backend.
"""

from typing import List, Dict
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage

# In-memory storage for chat history
_sessions: Dict[str, List[BaseMessage]] = {}

class InMemoryChatHistory(BaseChatMessageHistory):
    """Chat history backed by a local dictionary."""

    def __init__(self, session_id: str):
        self.session_id = session_id
        if session_id not in _sessions:
            _sessions[session_id] = []

    async def add_message(self, message: BaseMessage) -> None:
        _sessions[self.session_id].append(message)

    async def get_messages(self) -> List[BaseMessage]:
        return _sessions[self.session_id]

    async def clear(self) -> None:
        if self.session_id in _sessions:
            _sessions[self.session_id] = []

class ChatHistory:
    """Factory for In-memory chat history."""

    @classmethod
    def get_session_history(cls, session_id: str, config: dict = None) -> InMemoryChatHistory:
        return InMemoryChatHistory(session_id)
