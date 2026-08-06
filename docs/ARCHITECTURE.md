# Erseno Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (Next.js)                      │
│  Chat | Memory | Projects | Research | Code | Knowledge     │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│                    API Gateway (FastAPI)                     │
│  Authentication | Rate Limiting | Request Validation        │
└─────────────────────┬───────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        │             │             │
    ┌───▼─────┐  ┌───▼─────┐  ┌──▼──────┐
    │ Chat    │  │ Memory  │  │ Search  │
    │ Service │  │ Service │  │ Service │
    └───┬─────┘  └───┬─────┘  └──┬──────┘
        │            │            │
        └─────────────┼────────────┘
                      │
        ┌─────────────┼──────────────────┐
        │             │                  │
    ┌───▼──────────┐  │  ┌───────────────▼──────┐
    │ Memory       │  │  │ Knowledge Graph      │
    │ - Short-term │  │  │ - Neo4j              │
    │ - Long-term  │  │  │ - Relationships      │
    │ - Semantic   │  │  │ - Reasoning          │
    └──────────────┘  │  └──────────────────────┘
                      │
        ┌─────────────┼──────────────────┐
        │             │                  │
    ┌───▼──────────┐  │  ┌───────────────▼──────┐
    │ Vector DB    │  │  │ PostgreSQL           │
    │ - Qdrant     │  │  │ - Conversations      │
    │ - Embeddings │  │  │ - Documents          │
    │ - Semantic   │  │  │ - Metadata           │
    └──────────────┘  │  └──────────────────────┘
                      │
                ┌─────▼─────┐
                │   Redis   │
                │ - Cache   │
                │ - Sessions│
                └───────────┘
```

## Core Services

### 1. Chat Service
**Responsibility**: Handle user conversations and generate responses

```python
ConversationManager
├── create_conversation()
├── add_message()
├── retrieve_context()
├── generate_response()
└── save_memory()
```

**Pipeline**:
- User Input
- Intent Detection
- Memory Retrieval
- Knowledge Graph Search
- Vector Search
- Context Ranking
- LLM Generation
- Memory Update

### 2. Memory Service
**Responsibility**: Manage all memory layers

```
Memory Hierarchy:
├── Episodic Memory
│   └── Timeline of events, conversations
├── Semantic Memory
│   ├── Embeddings
│   └── Vector search index
├── Procedural Memory
│   └── How user solves problems
├── Long-term Memory
│   └── Persistent facts
├── Medium-term Memory
│   └── Recent conversations
└── Short-term Memory
    └── Current context
```

### 3. Knowledge Graph Service
**Responsibility**: Build and traverse knowledge graph

```
Node Types:
- Document
- Project
- Paper
- Code Repository
- Conversation
- Concept
- Person
- Task
- Goal
- Algorithm
- Decision
- Pattern

Relationships:
- references
- implements
- contradicts
- depends_on
- solves
- related_to
- created_for
- mentioned_in
```

### 4. Search Service
**Responsibility**: Multi-modal search

```
Search Types:
├── Vector Search (semantic)
├── Keyword Search (exact)
├── Graph Traversal (relationships)
├── Hybrid Search (combined)
└── Faceted Search (filtered)
```

### 5. Document Processing Service
**Responsibility**: Ingest and extract information

```
Supported Formats:
- PDF (PyMuPDF)
- Markdown (direct)
- Code (Tree-sitter)
- Images (OCR + Vision)
- Websites (BeautifulSoup)
- Research Papers (custom)
- Git Repositories (GitPython)

Processing Pipeline:
1. Format Detection
2. Content Extraction
3. Chunking & Indexing
4. Embedding Generation
5. Metadata Extraction
6. Knowledge Graph Integration
7. Relationship Discovery
```

### 6. Embedding Service
**Responsibility**: Generate and manage embeddings

```
Embedding Strategy:
- Model selection (OpenAI, BGE, E5, Nomic)
- Batch processing
- Caching
- Similarity search
- Dimension reduction for visualization
```

### 7. AI Agent Service
**Responsibility**: Proactive recommendations

```
Agent Capabilities:
- Anomaly Detection
  - Duplicate implementations
  - Security issues
  - Performance problems
  
- Recommendation Engine
  - Relevant papers
  - Useful projects
  - Similar patterns
  
- Notification System
  - Deadline reminders
  - Breaking changes
  - Updates to watched items
```

## Data Models

### Conversation
```python
{
  "id": str,
  "user_id": str,
  "title": str,
  "created_at": datetime,
  "updated_at": datetime,
  "messages": [Message],
  "embedding": vector,
  "tags": [str],
  "metadata": dict
}
```

### Message
```python
{
  "id": str,
  "conversation_id": str,
  "role": str,  # "user" | "assistant"
  "content": str,
  "embedding": vector,
  "sources": [str],  # Referenced memories/documents
  "created_at": datetime
}
```

### Memory
```python
{
  "id": str,
  "user_id": str,
  "type": str,  # "note" | "fact" | "insight" | "decision"
  "content": str,
  "embedding": vector,
  "created_at": datetime,
  "updated_at": datetime,
  "referenced_by": [str],  # Conversation IDs
  "relationships": [Relationship],
  "metadata": dict
}
```

### KnowledgeGraphNode
```python
{
  "id": str,
  "label": str,  # Node type
  "properties": dict,
  "embeddings": vector,
  "created_at": datetime,
  "updated_at": datetime
}
```

### Document
```python
{
  "id": str,
  "user_id": str,
  "title": str,
  "type": str,  # "pdf" | "markdown" | "code" | etc
  "content": str,
  "chunks": [Chunk],
  "metadata": dict,
  "source": str,  # URL or file path
  "uploaded_at": datetime
}
```

## Request/Response Pipeline

```
1. User Input
   └─> Validation & Sanitization

2. Intent Detection
   └─> Classify query type (search, generate, analyze, etc)

3. Memory Retrieval
   ├─> Semantic search (embeddings)
   ├─> Keyword search (BM25)
   ├─> Graph traversal (relationships)
   └─> Combine results with ranking

4. Context Building
   ├─> Select top-k relevant memories
   ├─> Extract connections
   ├─> Build context document
   └─> Format for LLM

5. LLM Generation
   ├─> System prompt (user's context)
   ├─> Few-shot examples (from memory)
   ├─> User query
   └─> Generate response

6. Response Enrichment
   ├─> Add source citations
   ├─> Extract relationships
   ├─> Identify new insights
   └─> Format for UI

7. Memory Update
   ├─> Save conversation
   ├─> Extract key information
   ├─> Generate embeddings
   ├─> Update knowledge graph
   └─> Index new relationships
```

## Database Schema Overview

### PostgreSQL Tables
```sql
users
├── id (PK)
├── email (unique)
├── name
├── preferences (JSONB)
└── created_at

conversations
├── id (PK)
├── user_id (FK)
├── title
├── metadata (JSONB)
├── created_at
└── updated_at

messages
├── id (PK)
├── conversation_id (FK)
├── user_id (FK)
├── role
├── content
├── sources (JSONB)
└── created_at

memories
├── id (PK)
├── user_id (FK)
├── type
├── content
├── metadata (JSONB)
├── created_at
└── updated_at

documents
├── id (PK)
├── user_id (FK)
├── title
├── type
├── source
├── processed (boolean)
└── created_at

embeddings
├── id (PK)
├── entity_type
├── entity_id
├── embedding (vector)
└── created_at
```

### Neo4j Nodes & Relationships
```
Node: Document
Rel: REFERENCES → Paper
Rel: IMPLEMENTS → Algorithm
Rel: RELATED_TO → Project

Node: Project
Rel: USES → Technology
Rel: DEPENDS_ON → Project
Rel: SOLVES → Problem

Node: Conversation
Rel: MENTIONS → Concept
Rel: REFERENCES → Document
Rel: DISCUSSES → Topic
```

## Scalability Considerations

### Horizontal Scaling
- Stateless FastAPI instances behind load balancer
- PostgreSQL with read replicas
- Redis cluster for caching
- Qdrant distributed deployment
- Celery worker pool

### Caching Strategy
- User context cache (Redis, 1 hour TTL)
- Embedding cache (Redis, 24 hour TTL)
- Knowledge graph cache (Redis)
- Database query cache

### Asynchronous Processing
- Embedding generation (Celery)
- Document processing (Celery)
- Knowledge graph updates (background tasks)
- Batch operations

## Security

### Authentication & Authorization
- OAuth 2.0 with JWT
- Role-based access control
- API key management

### Data Protection
- Encryption at rest (PostgreSQL)
- Encryption in transit (HTTPS)
- PII detection and handling
- Data retention policies

### Privacy
- Sensitive information masking
- User data isolation
- Audit logging
- GDPR compliance
