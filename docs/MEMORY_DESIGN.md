# Erseno Memory System Design

## Memory Hierarchy

### 1. Short-term Memory (Context Window)
**Duration**: Current session (conversation)  
**Storage**: In-memory, Redis cache  
**Capacity**: ~8K tokens  
**Purpose**: Active working context

```python
{
    "conversation_id": "conv_123",
    "messages": [Message],  # Current conversation
    "context": "...",       # Summarized history
    "entities": [],         # Named entities in conversation
    "expiry": 24_hours      # Auto-expire
}
```

### 2. Medium-term Memory (Recent Context)
**Duration**: Last 3 months  
**Storage**: PostgreSQL, Redis (cached)  
**Purpose**: Recent conversations and notes

```python
{
    "period": "recent",
    "conversations": Conversation[],
    "notes": Memory[],
    "projects_active": Project[],
    "priority": "high"  # Frequently accessed
}
```

### 3. Long-term Memory (Permanent)
**Duration**: Forever  
**Storage**: PostgreSQL  
**Purpose**: All historical data

```python
{
    "memory_id": "mem_123",
    "type": "fact|insight|decision",
    "content": "...",
    "created_at": datetime,
    "importance": 0.0-1.0,
    "references": ["conv_456", "doc_789"],
    "embedding": vector
}
```

### 4. Semantic Memory (Knowledge)
**Duration**: Forever  
**Storage**: Vector database (Qdrant)  
**Purpose**: Meaning-based retrieval

```python
{
    "entity_id": "doc_123",
    "entity_type": "document|code|paper",
    "embedding": vector,  # 1536 dims (or configurable)
    "metadata": {
        "title": "...",
        "summary": "...",
        "keywords": []
    }
}
```

### 5. Procedural Memory (How-To)
**Duration**: Forever  
**Storage**: Knowledge Graph + PostgreSQL  
**Purpose**: Patterns in problem-solving

```
Examples stored in graph:
- If problem_type → "authentication"
- Then relevant_solution → [solutions]
- Evidence → [past_projects, papers, code_snippets]
```

### 6. Episodic Memory (Timeline)
**Duration**: Forever  
**Storage**: PostgreSQL + Timeline Index  
**Purpose**: "What happened when"

```python
{
    "timestamp": datetime,
    "event_type": "conversation|project|discovery|decision",
    "description": "...",
    "participants": [user_id],  # Future: multi-user
    "related_items": [Memory, Document, Project],
    "mood": "positive|neutral|negative"  # Future tracking
}
```

### 7. Knowledge Graph Memory
**Duration**: Forever  
**Storage**: Neo4j  
**Purpose**: Relationships between everything

```
Nodes: Document, Project, Concept, Algorithm, Decision
Edges: references, implements, contradicts, depends_on, solves

Example pathway:
Research Paper X → references → Algorithm Y
Algorithm Y → implemented_in → Project A
Project A → uses → Technology Z
Technology Z → learned_in → Course W
```

## Memory Retrieval Strategy

### Single Query Pipeline

```
User Query: "What was that paper on medical imaging I read?"
      ↓
1. EMBEDDING SEARCH
   - Generate query embedding
   - Search Qdrant for similar embeddings
   - Return top 10 candidates
      ↓
2. KEYWORD SEARCH
   - Extract keywords: ["paper", "medical imaging"]
   - BM25 search on PostgreSQL
   - Return top 10 candidates
      ↓
3. GRAPH TRAVERSAL
   - Find "Medical Imaging" concept node
   - Traverse: Document → related_to → "Medical Imaging"
   - Return connected documents
      ↓
4. RANKING & FUSION
   - Combine all results
   - Weight by recency, relevance, frequency
   - Re-rank based on user profile
      ↓
5. CONTEXT BUILDING
   - Select top-3 results
   - Extract related memories
   - Format for LLM
      ↓
6. RESPONSE
   "The paper you're likely thinking of is [Title]..."
```

## Memory Organization

### By Type
- **Conversations**: All chat history
- **Notes**: User-created notes and ideas
- **Documents**: Ingested files and papers
- **Code**: Code snippets and repositories
- **Projects**: Active projects
- **Tasks**: TODOs and goals
- **Insights**: AI-generated insights
- **Decisions**: Important choices made

### By Domain
- **Academic**: Papers, research, learning
- **Professional**: Projects, work, code
- **Personal**: Goals, interests, preferences
- **Technical**: Stack, tools, patterns

### By Importance
- **Critical**: Must remember
- **Important**: Should remember
- **Reference**: Nice to have
- **Archived**: Historical

## Automatic Memory Creation

### From Conversations
```python
async def extract_and_store_memories(message: Message):
    # Extract key facts
    facts = await extract_facts(message.content)
    
    # Extract entities
    entities = await ner_model.predict(message.content)
    
    # Identify important statements
    important = await importance_classifier(message.content)
    
    # Store as memories
    for fact in important_facts:
        memory = Memory(
            type="fact",
            content=fact.text,
            source=message.id,
            importance=important.score
        )
        await store_memory(memory)
```

### From Documents
```python
async def process_document(doc: Document):
    # Extract sections
    sections = doc.extract_sections()
    
    # Generate summary
    summary = await generate_summary(doc.content)
    
    # Extract key concepts
    concepts = await extract_concepts(doc.content)
    
    # Create memories for each concept
    for concept in concepts:
        memory = Memory(
            type="insight",
            content=f"{concept} - {summary_excerpt}",
            source=doc.id,
            embedding=await embedding_model(concept)
        )
        await store_memory(memory)
```

### From Code
```python
async def index_codebase(repo: Repository):
    for file in repo.files:
        if is_code(file):
            # Parse AST
            ast = parse_ast(file.content)
            
            # Extract functions, classes
            entities = extract_entities(ast)
            
            # Create memory for each entity
            for entity in entities:
                memory = Memory(
                    type="code_entity",
                    content=format_entity(entity),
                    source=f"{repo.id}/{file.path}",
                    embedding=await embedding_model(entity.name)
                )
                await store_memory(memory)
```

## Memory Decay & Refresh

### Decay Algorithm
```python
def calculate_relevance(memory: Memory) -> float:
    age_days = (now() - memory.created_at).days
    
    # Base decay: exponential
    decay = 2 ** (-age_days / 30)
    
    # Boost factors
    if memory.is_frequently_referenced():
        decay *= 1.5
    
    if memory.matches_current_interests():
        decay *= 1.3
        
    if memory.is_recent_interaction():
        decay *= 2.0
    
    return decay * memory.importance
```

### Refresh Triggers
- User references old memory
- Related topic comes up
- Anniversary of memory
- Related research published
- User milestone reached

## Memory Privacy & Control

### User Controls
- View all memories
- Edit memories
- Delete memories
- Mark sensitive
- Tag memories
- Set visibility (private/shared)
- Merge duplicate memories
- Archive old memories

### Automatic Handling
```python
# Sensitive information detection
async def mask_pii(content: str) -> str:
    # Detect: emails, phone numbers, SSN, names
    # Mask: email → ***@***.com
    # Remove: location details, account numbers
    return masked_content

# Retention policies
retention_policy = {
    "passwords": 0,  # Never store
    "auth_tokens": 1,  # 1 day
    "sensitive_conversation": 30,  # 30 days
    "normal_conversation": 365,  # 1 year
    "research_material": float('inf')  # Forever
}
```

## Memory Usage Metrics

```python
# Track memory effectiveness
{
    "total_memories": 5234,
    "frequently_accessed": 234,  # Used >5 times
    "recently_useful": 89,        # Used in last week
    "forgotten": 4200,            # Never accessed again
    "embedding_hits": 892,        # Semantic search worked
    "graph_connections": 1253,    # Graph traversals
    "duplicate_rate": 0.12        # 12% likely duplicates
}
```

## Memory Optimization

### Deduplication
```python
async def find_duplicates():
    # Find similar memories by embedding
    for memory in memories:
        similar = search_embedding(memory.embedding, threshold=0.95)
        if len(similar) > 1:
            # Merge with highest-ranked
            await merge_memories(similar)
```

### Compression
```python
# Summarize old conversations
async def compress_old_memories():
    old_conversations = get_before_date(90.days_ago)
    for conv in old_conversations:
        summary = await summarize(conv)
        memory = Memory(
            type="conversation_summary",
            content=summary,
            references=[original_conv_id],
            importance=0.5
        )
        await store_memory(memory)
        await delete_full_conversation(conv)
```

### Selective Indexing
```python
# Only index highly relevant memories
if memory.importance > 0.7 or memory.frequent_access:
    await vectordb.index(memory)  # Add to Qdrant
    await graph_db.index(memory)   # Add to Neo4j
else:
    # Keep in cold storage (PostgreSQL only)
    pass
```

## Memory API

### User-Facing
```python
# Save a memory
POST /api/memory/create
{
    "content": "...",
    "type": "note|insight|decision",
    "tags": ["tag1", "tag2"],
    "importance": 0.8
}

# Search memories
POST /api/memory/search
{
    "query": "...",
    "type": "note",
    "date_from": "2024-01-01",
    "limit": 10
}

# Get timeline
GET /api/memory/timeline?date_from=2024-01-01

# Get memory stats
GET /api/memory/stats
```

### Internal Services
```python
# LLM uses this internally
get_context_for_query(query: str) -> str
get_user_profile() -> UserProfile
get_recent_decisions() -> List[Decision]
find_similar_problems(problem: str) -> List[Solution]
```

## Future Enhancements

- Temporal reasoning (before/after relationships)
- Emotion tracking (mood during memories)
- Forgetting simulation (realistic human memory)
- Active recall prompts (spaced repetition)
- Memory reconstruction (fill gaps with LLM)
- Multi-modal memory (images, audio, video)
- Shared memory (team knowledge)
- Memory export/backup
