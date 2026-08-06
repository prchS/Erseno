"""
Pydantic models for API requests/responses
"""

from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List, Any
from uuid import UUID


# Authentication Models
class UserCreate(BaseModel):
    """User creation request"""
    email: EmailStr
    name: str
    password: str


class UserResponse(BaseModel):
    """User response"""
    id: UUID
    email: str
    name: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class Token(BaseModel):
    """Token response"""
    access_token: str
    token_type: str = "bearer"


# Message Models
class MessageCreate(BaseModel):
    """Create a message"""
    content: str
    role: str = "user"


class MessageResponse(BaseModel):
    """Message response"""
    id: UUID
    conversation_id: UUID
    role: str
    content: str
    created_at: datetime
    sources: Optional[List[str]] = []
    
    class Config:
        from_attributes = True


# Conversation Models
class ConversationCreate(BaseModel):
    """Create a conversation"""
    title: Optional[str] = None


class ConversationResponse(BaseModel):
    """Conversation response"""
    id: UUID
    title: str
    created_at: datetime
    updated_at: datetime
    message_count: int = 0
    
    class Config:
        from_attributes = True


# Memory Models
class MemoryCreate(BaseModel):
    """Create a memory"""
    content: str
    type: str  # "note", "insight", "decision", "fact"
    tags: Optional[List[str]] = []
    importance: float = 0.5


class MemoryResponse(BaseModel):
    """Memory response"""
    id: UUID
    content: str
    type: str
    tags: List[str]
    importance: float
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Document Models
class DocumentCreate(BaseModel):
    """Create a document"""
    title: str
    file_type: str  # "pdf", "markdown", "code", etc


class DocumentResponse(BaseModel):
    """Document response"""
    id: UUID
    title: str
    file_type: str
    processed: bool
    created_at: datetime
    chunk_count: int = 0
    
    class Config:
        from_attributes = True


# Search Models
class SearchQuery(BaseModel):
    """Search query"""
    q: str
    search_type: str = "hybrid"  # "semantic", "keyword", "hybrid"
    limit: int = 10
    filters: Optional[dict] = {}


class SearchResult(BaseModel):
    """Search result"""
    id: str
    type: str  # "memory", "document", "conversation", etc
    title: str
    content: str
    score: float
    metadata: Optional[dict] = {}


# Chat Models
class ChatMessage(BaseModel):
    """Chat message"""
    role: str
    content: str


class ChatRequest(BaseModel):
    """Chat request"""
    conversation_id: Optional[UUID] = None
    message: str
    include_sources: bool = True


class ChatResponse(BaseModel):
    """Chat response"""
    conversation_id: UUID
    message_id: UUID
    content: str
    sources: Optional[List[SearchResult]] = []
    created_at: datetime
