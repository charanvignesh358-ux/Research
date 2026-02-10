# 🏗️ SYSTEM ARCHITECTURE DOCUMENTATION

## Table of Contents
1. [High-Level Architecture](#high-level-architecture)
2. [Component Breakdown](#component-breakdown)
3. [Data Flow](#data-flow)
4. [State Management](#state-management)
5. [Agent Communication](#agent-communication)
6. [RAG Pipeline](#rag-pipeline)
7. [WebSocket Protocol](#websocket-protocol)

---

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                             │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │          Next.js Frontend (Port 3000)                    │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐              │   │
│  │  │Dashboard │  │WebSocket │  │  Charts  │              │   │
│  │  │   UI     │  │  Client  │  │ & Stats  │              │   │
│  │  └──────────┘  └──────────┘  └──────────┘              │   │
│  └─────────────────────────────────────────────────────────┘   │
└──────────────────────────┬──────────────────────────────────────┘
                           │ HTTP/WS
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                        API GATEWAY                               │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │         FastAPI Backend (Port 8000)                      │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐              │   │
│  │  │   REST   │  │WebSocket │  │   CORS   │              │   │
│  │  │Endpoints │  │  Server  │  │Middleware│              │   │
│  │  └──────────┘  └──────────┘  └──────────┘              │   │
│  └─────────────────────────────────────────────────────────┘   │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                    ORCHESTRATION LAYER                           │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │              LangGraph State Machine                     │   │
│  │  ┌─────┐   ┌─────┐   ┌─────┐   ┌─────┐   ┌─────┐      │   │
│  │  │Plan │──▶│Search──▶│Read │──▶│Analyze──▶│Check│      │   │
│  │  └─────┘   └─────┘   └─────┘   └─────┘   └─────┘      │   │
│  │                                              │           │   │
│  │                                              ▼           │   │
│  │                                          ┌─────┐        │   │
│  │                                          │Report        │   │
│  │                                          └─────┘        │   │
│  └─────────────────────────────────────────────────────────┘   │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                ┌──────────┴──────────┐
                │                     │
                ▼                     ▼
┌─────────────────────────┐  ┌─────────────────────────┐
│    AGENT LAYER          │  │   EXTERNAL SERVICES     │
│  ┌────────────────┐     │  │  ┌────────────────┐    │
│  │ Planner Agent  │     │  │  │  OpenAI API    │    │
│  │ Searcher Agent │     │  │  │  Tavily API    │    │
│  │ Reader Agent   │     │  │  │  Web Scraping  │    │
│  │ Analyst Agent  │     │  │  └────────────────┘    │
│  │ Critic Agent   │     │  └─────────────────────────┘
│  │ Reporter Agent │     │
│  └────────────────┘     │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────────────────────────────────────────────┐
│                      DATA LAYER                                  │
│  ┌──────────────────┐         ┌──────────────────┐             │
│  │   ChromaDB       │         │  In-Memory       │             │
│  │ (Vector Store)   │         │     State        │             │
│  │ • Embeddings     │         │ • Logs           │             │
│  │ • Documents      │         │ • Progress       │             │
│  │ • Metadata       │         │ • Temp Results   │             │
│  └──────────────────┘         └──────────────────┘             │
└─────────────────────────────────────────────────────────────────┘
```

---

## Component Breakdown

### **1. Frontend Components**

```typescript
app/
├── page.tsx                    // Main dashboard
│   ├── ResearchDashboard       // Container component
│   │   ├── InputSection        // Task input & controls
│   │   ├── PipelineProgress    // Visual agent workflow
│   │   ├── ResearchCard[]      // Reusable result cards
│   │   └── SystemLogs          // Real-time logs
│   └── WebSocketClient         // WS connection manager
│
├── layout.tsx                  // Root layout
└── globals.css                 // Global styles + Tailwind
```

### **2. Backend Components**

```python
backend/app/
├── main.py                     // FastAPI app + WebSocket
│   ├── ResearchRequest         // Pydantic model
│   ├── POST /research          // REST endpoint
│   ├── WS /ws/research         // WebSocket endpoint
│   └── ConnectionManager       // WS connection pool
│
├── graph.py                    // LangGraph workflow
│   ├── StateGraph              // Agent orchestration
│   ├── add_node()              // Register agents
│   └── add_edge()              // Define flow
│
├── model.py                    // State definitions
│   └── AgentState              // TypedDict with all fields
│
└── agents/                     // Individual agents
    ├── new_planner.py          // Research planning
    ├── searcher.py             // Web search
    ├── reader.py               // Document processing
    ├── new_analyst.py          // Data analysis
    ├── fact_checker.py         // Verification
    └── new_reporter.py         // Report generation
```

### **3. RAG Service**

```python
services/
└── rag_service.py
    ├── ChromaDB Client         // Vector database
    ├── Embedding Function      // Sentence transformers
    ├── add_documents()         // Ingest & embed
    └── query()                 // Semantic search
```

---

## Data Flow

### **Complete Request Flow**

```
1. USER INPUT
   ↓
   User enters "AI in Healthcare" on dashboard
   ↓

2. WEBSOCKET CONNECTION
   ↓
   Frontend opens WS: ws://localhost:8000/ws/research
   Sends: { task: "AI in Healthcare" }
   ↓

3. BACKEND RECEIVES
   ↓
   ConnectionManager accepts connection
   Creates initial state:
   {
     task: "AI in Healthcare",
     logs: [],
     current_phase: "Planning",
     ...
   }
   ↓

4. LANGGRAPH EXECUTION
   ↓
   graph.astream(initial_state)
   ↓
   
   [Planner Agent]
   ├─ Calls GPT-4 to break down topic
   ├─ Generates 3 sub-questions
   └─ Updates state.project_scope
   ↓
   WS sends: { type: "phase_update", phase: "Planning", data: {...} }
   ↓
   
   [Searcher Agent]
   ├─ Queries Tavily API with sub-questions
   ├─ Retrieves articles, papers, URLs
   └─ Updates state.literature_review
   ↓
   WS sends: { type: "phase_update", phase: "Search", data: {...} }
   ↓
   
   [Reader Agent]
   ├─ Processes retrieved content
   ├─ Chunks documents (500 char chunks)
   ├─ Generates embeddings
   ├─ Stores in ChromaDB
   ├─ Performs semantic search
   └─ Updates state.retrieved_chunks (Top-3)
   ↓
   WS sends: { type: "phase_update", phase: "Reading & RAG", data: {...} }
   ↓
   
   [Analyst Agent]
   ├─ Analyzes Top-3 chunks
   ├─ Extracts key insights
   ├─ Identifies patterns
   ├─ Generates statistics
   └─ Updates state.architecture_design + statistics
   ↓
   WS sends: { type: "phase_update", phase: "Analysis", data: {...} }
   ↓
   
   [Fact Checker Agent]
   ├─ Verifies claims from analysis
   ├─ Cross-references sources
   ├─ Calculates confidence scores
   └─ Updates state.evaluation_metrics
   ↓
   WS sends: { type: "phase_update", phase: "Fact Checking", data: {...} }
   ↓
   
   [Reporter Agent]
   ├─ Compiles all data
   ├─ Generates structured report
   ├─ Adds citations & metadata
   └─ Updates state.final_paper
   ↓
   WS sends: { type: "phase_update", phase: "Report Generation", data: {...} }
   ↓

5. COMPLETION
   ↓
   WS sends: { type: "complete", message: "Research complete" }
   ↓

6. FRONTEND RENDERING
   ↓
   Dashboard displays all sections:
   ├─ Research Plan
   ├─ Search Information
   ├─ Top-3 Retrieved Chunks ⭐
   ├─ Analysis & Insights
   ├─ Statistics (charts)
   ├─ Fact Verification
   └─ Final Report (with download)
```

---

## State Management

### **AgentState Schema**

```python
class AgentState(TypedDict):
    # Input
    task: str                           # User's research topic
    
    # Workflow Control
    logs: List[str]                     # System logs (additive)
    current_phase: str                  # Current agent phase
    
    # Agent Outputs
    project_scope: Dict[str, Any]       # { plan: List[str] }
    literature_review: List[str]        # Search results
    retrieved_chunks: List[Dict]        # Top-K RAG results
    architecture_design: str            # Analysis summary
    statistics: List[Dict]              # Chart data
    images: List[str]                   # Image URLs
    evaluation_metrics: Dict[str, Any]  # Verification results
    final_paper: str                    # Complete report
    
    # LangChain Messages
    messages: List[BaseMessage]         # Conversation history
```

### **State Updates**

Each agent returns a **partial state update**:

```python
def planner_node(state: AgentState):
    # Read from state
    task = state['task']
    logs = state.get('logs', [])
    
    # Do work
    plan = generate_plan(task)
    logs.append("[Planner] Plan created")
    
    # Return updates (not full state)
    return {
        "project_scope": {"plan": plan},
        "logs": logs,
        "current_phase": "Search"
    }
```

LangGraph **merges** this with existing state automatically.

---

## Agent Communication

### **Sequential Pipeline**

Agents pass data through the shared state:

```
Planner
  ↓ (updates project_scope)
Searcher (reads project_scope.plan)
  ↓ (updates literature_review)
Reader (reads literature_review)
  ↓ (updates retrieved_chunks)
Analyst (reads retrieved_chunks)
  ↓ (updates architecture_design)
Fact Checker (reads architecture_design + retrieved_chunks)
  ↓ (updates evaluation_metrics)
Reporter (reads ALL previous outputs)
  ↓ (updates final_paper)
END
```

### **No Direct Agent-to-Agent Communication**

- Agents don't call each other
- All communication via shared state
- LangGraph handles orchestration
- Enables parallel execution (future enhancement)

---

## RAG Pipeline

### **Document Ingestion**

```
1. RECEIVE TEXT
   ↓
   Raw content from Searcher Agent
   ↓

2. CHUNKING
   ↓
   Split into 500-character chunks with overlap
   ↓

3. EMBEDDING
   ↓
   Generate vector embeddings using Sentence Transformers
   Model: all-MiniLM-L6-v2 (384 dimensions)
   ↓

4. STORAGE
   ↓
   Store in ChromaDB collection "research_docs"
   Metadata: { source: "document_name.pdf" }
   ↓

5. INDEXING
   ↓
   ChromaDB automatically indexes for fast retrieval
```

### **Query & Retrieval**

```
1. RECEIVE QUERY
   ↓
   User's research topic (e.g., "AI in Healthcare")
   ↓

2. QUERY EMBEDDING
   ↓
   Convert query to vector using same embedding model
   ↓

3. SIMILARITY SEARCH
   ↓
   ChromaDB computes cosine similarity with all stored chunks
   ↓

4. TOP-K SELECTION
   ↓
   Return 3 most similar chunks (K=3)
   ↓

5. FORMAT RESULTS
   ↓
   [
     {
       text: "chunk content...",
       source: "document.pdf",
       score: 0.92  // 1 - distance
     },
     ...
   ]
```

### **Similarity Scoring**

```python
# ChromaDB returns distances (lower = more similar)
# We convert to similarity scores (higher = more similar)

distance = 0.08  # from ChromaDB
similarity_score = 1 - distance  # 0.92

# Score interpretation:
# 0.90 - 1.00: Highly relevant
# 0.80 - 0.89: Good relevance
# 0.70 - 0.79: Moderate relevance
# < 0.70:      Low relevance
```

---

## WebSocket Protocol

### **Connection Lifecycle**

```
1. CLIENT CONNECT
   ↓
   const ws = new WebSocket('ws://localhost:8000/ws/research');
   ↓
   Server: ConnectionManager.connect(websocket)
   ↓

2. CLIENT SENDS TASK
   ↓
   ws.send(JSON.stringify({ task: "AI Ethics" }))
   ↓

3. SERVER PROCESSES
   ↓
   Start LangGraph pipeline
   For each agent completion:
     ├─ Extract node_name and node_state
     ├─ Format update message
     └─ Send via WebSocket
   ↓

4. CLIENT RECEIVES UPDATES
   ↓
   ws.onmessage = (event) => {
     const data = JSON.parse(event.data);
     updateUI(data);
   }
   ↓

5. PIPELINE COMPLETES
   ↓
   Server sends: { type: "complete", ... }
   ↓

6. CONNECTION CLOSE
   ↓
   Client or server closes connection
   Server: ConnectionManager.disconnect(websocket)
```

### **Message Types**

#### **1. Status Message**
```json
{
  "type": "status",
  "phase": "started",
  "message": "Research pipeline initiated"
}
```

#### **2. Phase Update**
```json
{
  "type": "phase_update",
  "phase": "Analysis",
  "node": "analyst",
  "logs": [
    "[Analyst] Analyzing 3 chunks...",
    "[Analyst] Extracted 5 insights"
  ],
  "data": {
    "project_scope": { "plan": [...] },
    "retrieved_chunks": [...],
    "architecture_design": "...",
    "statistics": [...]
  }
}
```

#### **3. Complete Message**
```json
{
  "type": "complete",
  "message": "Research pipeline completed successfully"
}
```

#### **4. Error Message**
```json
{
  "type": "error",
  "message": "Error in research pipeline: ..."
}
```

---

## Performance Considerations

### **Bottlenecks**

1. **LLM API Calls** (2-5 seconds each)
   - Planner: 1 call
   - Analyst: 1 call
   - Fact Checker: 1 call
   - Reporter: 1 call
   - Total: ~8-20 seconds

2. **Web Search** (1-3 seconds)
   - Tavily API network latency
   - Multiple search queries

3. **Embedding Generation** (0.5-2 seconds)
   - CPU-bound operation
   - Scales with document size

4. **Vector Search** (<100ms)
   - Very fast with proper indexing

### **Optimization Strategies**

1. **Parallel API Calls** (Future)
   ```python
   # Run multiple agents in parallel where possible
   async def parallel_search():
       results = await asyncio.gather(
           search_tavily(),
           search_duckduckgo(),
           search_arxiv()
       )
   ```

2. **Caching**
   ```python
   # Cache frequent search results
   @lru_cache(maxsize=100)
   def search_with_cache(query: str):
       return tavily_search(query)
   ```

3. **Streaming LLM Responses**
   ```python
   # Stream tokens as they're generated
   async for chunk in model.astream(prompt):
       await websocket.send_json({"token": chunk})
   ```

4. **Background Jobs**
   ```python
   # Queue heavy tasks
   from celery import Celery
   
   @celery.task
   def generate_report_async(state):
       return reporter_node(state)
   ```

---

## Security Considerations

### **API Key Protection**
- Store in `.env` file (never commit)
- Use environment variables in production
- Rotate keys regularly

### **CORS Configuration**
```python
# Development: Allow all
allow_origins=["*"]

# Production: Specific domains
allow_origins=["https://yourdomain.com", "https://app.yourdomain.com"]
```

### **Rate Limiting**
```python
from slowapi import Limiter

limiter = Limiter(key_func=lambda: request.client.host)

@app.post("/research")
@limiter.limit("5/minute")  # Max 5 requests per minute
async def run_research(request: ResearchRequest):
    ...
```

### **Input Validation**
```python
class ResearchRequest(BaseModel):
    task: str = Field(min_length=3, max_length=500)
    depth: str = Field(regex="^(standard|deep|comprehensive)$")
```

### **WebSocket Authentication**
```python
async def research_websocket(websocket: WebSocket, token: str):
    if not verify_token(token):
        await websocket.close(code=4001, reason="Unauthorized")
        return
    # ... rest of handler
```

---

## Monitoring & Logging

### **Structured Logging**
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def planner_node(state: AgentState):
    logger.info(f"Planner started for task: {state['task']}")
    # ...
    logger.info(f"Planner completed. Plan: {plan}")
```

### **Metrics Collection**
```python
from prometheus_client import Counter, Histogram

research_requests = Counter('research_requests_total', 'Total research requests')
research_duration = Histogram('research_duration_seconds', 'Research duration')

@research_duration.time()
def run_research(task: str):
    research_requests.inc()
    # ... execute pipeline
```

### **Error Tracking**
```python
import sentry_sdk

sentry_sdk.init(dsn="your-sentry-dsn")

try:
    result = graph.invoke(state)
except Exception as e:
    sentry_sdk.capture_exception(e)
    raise
```

---

## Scaling Strategy

### **Horizontal Scaling**

```
Load Balancer (NGINX)
    │
    ├─── Backend Instance 1 (Port 8001)
    ├─── Backend Instance 2 (Port 8002)
    └─── Backend Instance 3 (Port 8003)
         │
         └─── Shared ChromaDB (Redis/PostgreSQL)
```

### **Vertical Scaling**

- **CPU**: More cores for embedding generation
- **RAM**: Larger vector cache
- **GPU**: CUDA-accelerated embeddings

### **Database Scaling**

```python
# Replace ChromaDB with Pinecone/Weaviate for production
from pinecone import Pinecone

pc = Pinecone(api_key="...")
index = pc.Index("research-docs")

# Same interface, better performance at scale
```

---

## Troubleshooting Guide

### **Debug WebSocket Issues**

```javascript
// Browser console
ws.onerror = (error) => {
  console.error('WebSocket error:', error);
};

ws.onclose = (event) => {
  console.log('WebSocket closed:', event.code, event.reason);
};
```

### **Debug Agent Pipeline**

```python
# Add print statements
def planner_node(state: AgentState):
    print(f"=== PLANNER DEBUG ===")
    print(f"Input task: {state['task']}")
    print(f"Current state keys: {state.keys()}")
    # ...
    print(f"Output plan: {plan}")
    print(f"===================")
    return {...}
```

### **Debug RAG Retrieval**

```python
# Test RAG independently
from backend.app.services.rag_service import RAGService

# Add documents
RAGService.add_documents(["test doc 1", "test doc 2"], source="test")

# Query
results = RAGService.query("test query", n_results=3)
print(f"Retrieved {len(results)} chunks:")
for i, chunk in enumerate(results):
    print(f"Chunk {i+1}: {chunk['text'][:100]}... (Score: {chunk['score']})")
```

---

## Future Enhancements

### **Phase 1: Core Improvements**
- [ ] Add request queueing for concurrent users
- [ ] Implement caching layer (Redis)
- [ ] Add user authentication (JWT)
- [ ] Support PDF upload for custom documents

### **Phase 2: Advanced Features**
- [ ] Multi-model support (GPT-4, Claude, Llama)
- [ ] Custom agent creation via UI
- [ ] Research history with search
- [ ] Export to PDF/DOCX/LaTeX

### **Phase 3: Enterprise Features**
- [ ] Role-based access control
- [ ] Team collaboration
- [ ] API usage analytics
- [ ] Custom model fine-tuning
- [ ] White-label deployment

---

<div align="center">

**Architecture Documentation v2.0**  
Last Updated: 2024-02-10

</div>
