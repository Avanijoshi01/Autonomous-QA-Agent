# System Architecture

## Overview

The Autonomous QA Agent follows a modular, layered architecture designed for maintainability, scalability, and extensibility.

## Architecture Layers

```
┌─────────────────────────────────────────────────────────────────┐
│                      PRESENTATION LAYER                          │
│  ┌──────────────────────┐         ┌──────────────────────┐     │
│  │   Streamlit UI       │         │   FastAPI REST API   │     │
│  │   (app.py)           │         │   (backend.py)       │     │
│  │   - File uploads     │         │   - /ingest          │     │
│  │   - Test case view   │         │   - /generate-tests  │     │
│  │   - Script download  │         │   - /generate-script │     │
│  └──────────────────────┘         └──────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                       BUSINESS LOGIC LAYER                       │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    Agent Orchestration                    │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐        │  │
│  │  │ Knowledge  │  │ Test Case  │  │   Script   │        │  │
│  │  │    Base    │→ │   Agent    │→ │   Agent    │        │  │
│  │  │   Agent    │  │            │  │            │        │  │
│  │  └────────────┘  └────────────┘  └────────────┘        │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                        SERVICE LAYER                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   Document   │  │   Embedding  │  │     LLM      │         │
│  │   Parsers    │  │   Service    │  │   Service    │         │
│  │              │  │              │  │              │         │
│  │ - MD Parser  │  │ - SentTrans  │  │ - Groq API   │         │
│  │ - TXT Parser │  │ - Vectorize  │  │ - Ollama     │         │
│  │ - JSON Parser│  │ - Similarity │  │ - Prompting  │         │
│  │ - HTML Parser│  │              │  │              │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                         DATA LAYER                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   ChromaDB   │  │  Embeddings  │  │   Session    │         │
│  │  Vector DB   │  │    Cache     │  │    State     │         │
│  │              │  │              │  │              │         │
│  │ - Collections│  │ - Model      │  │ - Test Cases │         │
│  │ - Metadata   │  │ - Vectors    │  │ - Documents  │         │
│  │ - Persistence│  │              │  │ - HTML       │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
```

## Component Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Interface                           │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Knowledge Base Agent                        │
│                                                                   │
│  Input: Documents (MD, TXT, JSON, HTML)                         │
│  Process:                                                         │
│    1. Parse documents                                            │
│    2. Chunk text (800 chars, 150 overlap)                       │
│    3. Generate embeddings (384-dim)                             │
│    4. Store in ChromaDB                                          │
│  Output: Indexed knowledge base                                  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                       Test Case Agent                            │
│                                                                   │
│  Input: User query + Knowledge base                             │
│  Process:                                                         │
│    1. Generate query embedding                                   │
│    2. Retrieve top-k chunks (RAG)                               │
│    3. Construct prompt with context                             │
│    4. Call LLM (Groq/Ollama)                                    │
│    5. Parse JSON response                                        │
│  Output: Structured test cases                                   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                         Script Agent                             │
│                                                                   │
│  Input: Test case + HTML + Knowledge base                       │
│  Process:                                                         │
│    1. Analyze test case requirements                            │
│    2. Extract HTML structure                                     │
│    3. Retrieve relevant docs                                     │
│    4. Construct prompt                                           │
│    5. Call LLM for script generation                            │
│    6. Extract Python code                                        │
│  Output: Executable Selenium script                              │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
┌──────────┐
│  User    │
└────┬─────┘
     │ 1. Upload documents
     ▼
┌─────────────────┐
│  Document       │
│  Parser         │
└────┬────────────┘
     │ 2. Parsed content
     ▼
┌─────────────────┐
│  Text           │
│  Chunker        │
└────┬────────────┘
     │ 3. Text chunks
     ▼
┌─────────────────┐
│  Embedding      │
│  Generator      │
└────┬────────────┘
     │ 4. Vector embeddings
     ▼
┌─────────────────┐
│  ChromaDB       │
│  Storage        │
└────┬────────────┘
     │ 5. Query
     ▼
┌─────────────────┐
│  Vector         │
│  Search         │
└────┬────────────┘
     │ 6. Retrieved context
     ▼
┌─────────────────┐
│  Prompt         │
│  Constructor    │
└────┬────────────┘
     │ 7. Prompt + context
     ▼
┌─────────────────┐
│  LLM            │
│  (Groq/Ollama)  │
└────┬────────────┘
     │ 8. Generated response
     ▼
┌─────────────────┐
│  Response       │
│  Parser         │
└────┬────────────┘
     │ 9. Structured output
     ▼
┌─────────────────┐
│  User           │
│  Interface      │
└─────────────────┘
```

## Sequence Diagram: Test Case Generation

```
User          UI          TestCaseAgent    KnowledgeBase    LLM
 │             │                │                │           │
 │─Enter Query─>               │                │           │
 │             │                │                │           │
 │             │─generate_test_cases()──>       │           │
 │             │                │                │           │
 │             │                │─query(text)───>│           │
 │             │                │                │           │
 │             │                │<─context_docs──│           │
 │             │                │                │           │
 │             │                │─build_prompt()─│           │
 │             │                │                │           │
 │             │                │─call_llm()─────────────>  │
 │             │                │                │           │
 │             │                │<─response──────────────────│
 │             │                │                │           │
 │             │                │─parse_json()───│           │
 │             │                │                │           │
 │             │<─test_cases────│                │           │
 │             │                │                │           │
 │<─Display────│                │                │           │
 │             │                │                │           │
```

## Class Diagram

```
┌─────────────────────────┐
│   KnowledgeBase         │
├─────────────────────────┤
│ - client: ChromaClient  │
│ - collection: Collection│
│ - embedding_model       │
│ - documents: List       │
│ - html_content: str     │
├─────────────────────────┤
│ + create_collection()   │
│ + ingest_document()     │
│ + ingest_documents()    │
│ + query()               │
│ + get_html_content()    │
│ + clear()               │
└─────────────────────────┘
            △
            │
            │ uses
            │
┌─────────────────────────┐
│   TestCaseAgent         │
├─────────────────────────┤
│ - kb: KnowledgeBase     │
│ - llm_provider: str     │
│ - groq_api_key: str     │
├─────────────────────────┤
│ + generate_test_cases() │
│ - _call_groq()          │
│ - _call_ollama()        │
│ - _call_llm()           │
│ + format_markdown()     │
└─────────────────────────┘
            △
            │
            │ uses
            │
┌─────────────────────────┐
│   ScriptAgent           │
├─────────────────────────┤
│ - kb: KnowledgeBase     │
│ - llm_provider: str     │
│ - groq_api_key: str     │
├─────────────────────────┤
│ + generate_script()     │
│ - _call_groq()          │
│ - _call_ollama()        │
│ - _call_llm()           │
│ - _extract_code()       │
└─────────────────────────┘

┌─────────────────────────┐
│   EmbeddingModel        │
├─────────────────────────┤
│ - model: SentenceTransf │
├─────────────────────────┤
│ + embed_text()          │
│ + embed_texts()         │
│ + get_dimension()       │
└─────────────────────────┘

┌─────────────────────────┐
│   DocumentParser        │
├─────────────────────────┤
│ + parse_markdown()      │
│ + parse_text()          │
│ + parse_json()          │
│ + parse_html()          │
│ + parse_document()      │
│ + chunk_text()          │
└─────────────────────────┘
```

## Technology Stack Details

### Frontend Layer
- **Streamlit 1.31.0**
  - Interactive UI components
  - File upload handling
  - Session state management
  - Real-time updates

### Backend Layer
- **FastAPI 0.109.0**
  - RESTful API endpoints
  - Async request handling
  - Automatic API documentation
  - CORS middleware

### Agent Layer
- **Custom Python Agents**
  - Knowledge base management
  - Test case generation logic
  - Script generation logic
  - RAG pipeline implementation

### Service Layer
- **ChromaDB 0.4.22**
  - Vector storage and retrieval
  - Similarity search
  - Metadata filtering
  - Persistence

- **sentence-transformers 2.3.1**
  - all-MiniLM-L6-v2 model
  - 384-dimensional embeddings
  - Fast inference
  - CPU-friendly

- **Groq API**
  - llama-3.1-70b-versatile
  - Fast inference (~5-10s)
  - Cloud-based
  - API key required

- **Ollama (Alternative)**
  - Local LLM execution
  - Privacy-focused
  - No API key needed
  - Slower inference (~15-30s)

### Testing Layer
- **Selenium 4.17.2**
  - WebDriver automation
  - Cross-browser support
  - Element interaction
  - Assertions

## Design Patterns

### 1. Repository Pattern
- `KnowledgeBase` acts as repository for documents
- Abstracts ChromaDB operations
- Provides clean interface for data access

### 2. Strategy Pattern
- LLM provider selection (Groq vs Ollama)
- Pluggable document parsers
- Flexible embedding models

### 3. Factory Pattern
- Document parser selection based on file type
- Agent instantiation
- Embedding model creation

### 4. Singleton Pattern
- ChromaDB client (per session)
- Embedding model (loaded once)
- Session state (Streamlit)

## Scalability Considerations

### Horizontal Scaling
- Stateless API design
- Multiple FastAPI instances
- Load balancer distribution
- Shared ChromaDB instance

### Vertical Scaling
- Increase memory for larger documents
- GPU for faster embeddings
- More CPU cores for parallel processing

### Performance Optimization
- Embedding caching
- Query result caching
- Batch processing
- Async operations

## Security Architecture

### Authentication & Authorization
- API key management (.env)
- No user authentication (single-user)
- Future: OAuth2, JWT tokens

### Data Security
- Local document storage
- No data persistence beyond session
- Secure API communication (HTTPS)
- Environment variable protection

### Input Validation
- File type checking
- Size limits
- Content sanitization
- SQL injection prevention (N/A)

## Monitoring & Logging

### Current Implementation
- Console logging
- Error messages in UI
- Basic exception handling

### Future Enhancements
- Structured logging (JSON)
- Log aggregation (ELK stack)
- Performance metrics
- Usage analytics
- Error tracking (Sentry)

## Deployment Architecture

### Local Development
```
Developer Machine
├── Python 3.9+
├── Virtual Environment
├── Streamlit (port 8501)
├── FastAPI (port 8000)
├── ChromaDB (local)
└── Ollama (optional)
```

### Production Deployment
```
Cloud Infrastructure (AWS/Azure/GCP)
├── Load Balancer
├── Application Servers (FastAPI)
│   ├── Instance 1
│   ├── Instance 2
│   └── Instance N
├── Vector Database (ChromaDB Cloud)
├── LLM Service (Groq API)
└── Monitoring & Logging
```

## Future Architecture Enhancements

### Microservices
- Separate services for each agent
- Message queue (RabbitMQ/Kafka)
- Service mesh (Istio)

### Caching Layer
- Redis for query caching
- CDN for static assets
- Result caching

### Database
- PostgreSQL for metadata
- S3 for document storage
- Backup and recovery

### CI/CD
- GitHub Actions
- Automated testing
- Docker containers
- Kubernetes orchestration

---

This architecture provides a solid foundation for the Autonomous QA Agent while remaining flexible for future enhancements and scaling needs.
