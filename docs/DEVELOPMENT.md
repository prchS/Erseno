# Erseno Development Guide

## Prerequisites

- **Python**: 3.11+
- **Node.js**: 18+
- **Docker**: 24+
- **Git**: 2.40+
- **PostgreSQL**: 15+
- **Redis**: 7+

## Quick Start

### 1. Clone Repository
```bash
git clone <repository>
cd erseno
```

### 2. Setup Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
cp .env.example .env

# Run migrations
alembic upgrade head

# Start development server
python -m uvicorn app.main:app --reload
```

Backend runs at: `http://localhost:8000`

### 3. Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Setup environment variables
cp .env.example .env.local

# Start development server
npm run dev
```

Frontend runs at: `http://localhost:3000`

### 4. Setup Databases (Docker)

```bash
# Start PostgreSQL and Redis
docker-compose -f docker/compose.dev.yml up -d

# Verify containers
docker ps
```

## Project Structure

### Backend

```
backend/
├── app/
│   ├── main.py                 # FastAPI app entry
│   ├── config.py               # Configuration
│   └── dependencies.py         # Dependency injection
├── api/
│   ├── routes/
│   │   ├── chat.py            # Chat endpoints
│   │   ├── memory.py          # Memory endpoints
│   │   ├── documents.py       # Document endpoints
│   │   ├── search.py          # Search endpoints
│   │   └── auth.py            # Authentication
│   └── schemas.py             # Pydantic models
├── core/
│   ├── auth.py                # Authentication logic
│   ├── security.py            # Security utilities
│   └── constants.py           # Constants
├── models/
│   ├── database.py            # SQLAlchemy models
│   └── schemas.py             # Data schemas
├── services/
│   ├── chat_service.py        # Chat logic
│   ├── memory_service.py      # Memory logic
│   ├── search_service.py      # Search logic
│   ├── embedding_service.py   # Embeddings
│   ├── document_service.py    # Document processing
│   ├── kg_service.py          # Knowledge graph
│   └── llm_service.py         # LLM interactions
├── vectordb/
│   ├── qdrant_client.py       # Qdrant operations
│   └── embeddings.py          # Embedding utilities
├── kg/
│   ├── neo4j_client.py        # Neo4j operations
│   └── graph_utils.py         # Graph utilities
├── memory/
│   ├── manager.py             # Memory manager
│   └── layers.py              # Memory layers
├── agents/
│   ├── base_agent.py          # Base agent class
│   ├── proactive_agent.py     # Proactive recommendations
│   └── analysis_agent.py      # Analysis & insights
├── db/
│   ├── init.py                # Database init
│   ├── session.py             # Database session
│   └── migrations/            # Alembic migrations
├── tests/
│   ├── test_api.py
│   ├── test_services.py
│   └── test_integration.py
├── requirements.txt           # Python dependencies
├── .env.example              # Environment template
└── Dockerfile               # Container definition
```

### Frontend

```
frontend/
├── src/
│   ├── app/
│   │   ├── layout.tsx         # Root layout
│   │   ├── page.tsx           # Home page
│   │   └── globals.css        # Global styles
│   ├── components/
│   │   ├── Chat/
│   │   │   ├── ChatWindow.tsx
│   │   │   ├── MessageList.tsx
│   │   │   └── MessageInput.tsx
│   │   ├── Memory/
│   │   │   ├── MemoryBrowser.tsx
│   │   │   ├── MemoryEditor.tsx
│   │   │   └── MemorySearch.tsx
│   │   ├── Search/
│   │   │   ├── SearchBox.tsx
│   │   │   ├── SearchResults.tsx
│   │   │   └── FilterPanel.tsx
│   │   ├── Documents/
│   │   │   ├── DocumentUpload.tsx
│   │   │   └── DocumentList.tsx
│   │   ├── KnowledgeGraph/
│   │   │   ├── GraphVisualization.tsx
│   │   │   └── NodeDetail.tsx
│   │   └── Navigation.tsx
│   ├── lib/
│   │   ├── api.ts            # API client
│   │   ├── hooks.ts          # Custom hooks
│   │   └── utils.ts          # Utilities
│   ├── types/
│   │   └── index.ts          # TypeScript types
│   └── store/
│       └── index.ts          # State management
├── public/
│   └── ...                   # Static assets
├── tests/
│   ├── components/
│   └── integration/
├── package.json
├── tsconfig.json
├── tailwind.config.js
├── next.config.js
├── .env.example
└── Dockerfile
```

## Environment Variables

### Backend (.env)

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/erseno
REDIS_URL=redis://localhost:6379

# Authentication
SECRET_KEY=your-secret-key-change-this
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# LLM
OPENAI_API_KEY=sk-...
LLM_MODEL=gpt-4

# Vector Database
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=

# Graph Database
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=

# Embeddings
EMBEDDING_MODEL=text-embedding-3-small

# Environment
DEBUG=True
ENVIRONMENT=development
```

### Frontend (.env.local)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000

# Feature flags
NEXT_PUBLIC_ENABLE_GRAPH=true
NEXT_PUBLIC_ENABLE_RESEARCH=false
```

## Running Tests

### Backend

```bash
cd backend

# Install test dependencies
pip install pytest pytest-cov pytest-asyncio

# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_api.py

# Run with verbose output
pytest -v
```

### Frontend

```bash
cd frontend

# Install test dependencies
npm install --save-dev jest @testing-library/react

# Run tests
npm test

# Run with coverage
npm test -- --coverage

# Watch mode
npm test -- --watch
```

## Database Migrations

### Create New Migration

```bash
cd backend

# Auto-generate migration
alembic revision --autogenerate -m "Add new feature"

# Or manually
alembic revision -m "Add new table"
```

### Apply Migrations

```bash
# Apply latest
alembic upgrade head

# Apply specific revision
alembic upgrade <revision_id>

# Rollback one migration
alembic downgrade -1
```

## Docker Development

### Build and Run

```bash
# Build all services
docker-compose -f docker/compose.dev.yml build

# Start all services
docker-compose -f docker/compose.dev.yml up

# View logs
docker-compose -f docker/compose.dev.yml logs -f

# Stop services
docker-compose -f docker/compose.dev.yml down
```

### Useful Commands

```bash
# Enter backend container shell
docker-compose -f docker/compose.dev.yml exec backend bash

# Run migrations in container
docker-compose -f docker/compose.dev.yml exec backend alembic upgrade head

# View database
docker-compose -f docker/compose.dev.yml exec db psql -U erseno -d erseno
```

## API Development

### Adding New Endpoint

1. Create schema in `api/schemas.py`:
```python
from pydantic import BaseModel

class MyRequest(BaseModel):
    field: str

class MyResponse(BaseModel):
    result: str
```

2. Create route in `api/routes/my_route.py`:
```python
from fastapi import APIRouter, Depends
from app.api.schemas import MyRequest, MyResponse
from app.services import my_service

router = APIRouter(prefix="/api/my", tags=["my"])

@router.post("/endpoint", response_model=MyResponse)
async def my_endpoint(request: MyRequest):
    result = await my_service.process(request.field)
    return MyResponse(result=result)
```

3. Include in `app/main.py`:
```python
from app.api.routes import my_route
app.include_router(my_route.router)
```

## Code Quality

### Linting

```bash
# Install linting tools
pip install black flake8 isort mypy

# Format code
black app/

# Sort imports
isort app/

# Check style
flake8 app/

# Type checking
mypy app/
```

### Pre-commit Hooks

```bash
# Install pre-commit
pip install pre-commit

# Setup hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

## Debugging

### Backend Debugging

```python
# Add breakpoint in code
breakpoint()  # Python 3.7+

# Or use pdb
import pdb; pdb.set_trace()

# Run with debugging
python -m pdb -m uvicorn app.main:app
```

### Frontend Debugging

- Open DevTools (F12)
- Set breakpoints in Sources tab
- Use console for debugging

## Performance Profiling

### Backend

```bash
# Install profiling tools
pip install py-spy memory_profiler

# Profile with py-spy
py-spy record -o profile.svg -- python -m uvicorn app.main:app

# Memory profiling
python -m memory_profiler script.py
```

### Frontend

- Use Chrome DevTools Performance tab
- Lighthouse audits
- React DevTools profiler

## Documentation

### API Documentation

- Automatic: http://localhost:8000/docs (Swagger UI)
- Alternative: http://localhost:8000/redoc (ReDoc)

### Code Documentation

```python
"""
Module docstring.
"""

def function(param: str) -> str:
    """
    Function description.
    
    Args:
        param: Parameter description
        
    Returns:
        Return value description
        
    Raises:
        ValueError: When condition
    """
    pass
```

## Troubleshooting

### Common Issues

**Backend won't start**
- Check PostgreSQL is running: `docker ps`
- Check Redis is running: `docker ps`
- Check environment variables: `cat .env`
- Check port 8000 is not in use: `lsof -i :8000`

**Frontend won't start**
- Clear node_modules: `rm -rf node_modules && npm install`
- Clear .next: `rm -rf .next`
- Check port 3000 is not in use: `lsof -i :3000`

**Database errors**
- Reset database: `docker-compose exec db dropdb erseno && docker-compose exec db createdb erseno`
- Run migrations: `alembic upgrade head`

## Contributing

1. Create feature branch: `git checkout -b feature/my-feature`
2. Make changes following code style
3. Write tests
4. Run tests and linting
5. Commit with clear message
6. Push and create pull request

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Redis Documentation](https://redis.io/docs/)
- [Neo4j Documentation](https://neo4j.com/docs/)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
