"""API routes package"""

from . import health, auth, chat, memory, search, documents

__all__ = [
    "health",
    "auth",
    "chat",
    "memory",
    "search",
    "documents"
]
