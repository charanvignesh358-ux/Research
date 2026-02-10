# 📚 USAGE GUIDE - Autonomous Research Agent

## Table of Contents
1. [Getting Started](#getting-started)
2. [Basic Usage](#basic-usage)
3. [Advanced Features](#advanced-features)
4. [Research Examples](#research-examples)
5. [API Usage](#api-usage)
6. [Customization](#customization)
7. [Tips & Best Practices](#tips--best-practices)
8. [Troubleshooting](#troubleshooting)

---

## Getting Started

### Initial Setup

**1. Run Setup Script**
```bash
# Windows
setup.bat

# Linux/Mac
chmod +x setup.sh
./setup.sh
```

**2. Configure API Keys**

Edit `.env` file:
```env
OPENAI_API_KEY=sk-your-actual-key-here
TAVILY_API_KEY=tvly-your-actual-key-here  # Optional
```

**3. Start Application**
```bash
# Windows
start.bat

# Linux/Mac
chmod +x start.sh
./start.sh
```

**4. Access Dashboard**
- Open browser to http://localhost:3000
- Backend API docs at http://localhost:8000/docs

---

## Basic Usage

### Conducting a Simple Research

1. **Enter Topic**
   ```
   Example: "Artificial Intelligence in Healthcare"
   ```

2. **Select Depth**
   - **Standard**: Quick overview (2-3 minutes)
   - **Deep**: Comprehensive analysis (3-5 minutes)
   - **Comprehensive**: Extensive research (5-10 minutes)

3. **Start Research**
   - Click "Start Research" button
   - Watch real-time progress through pipeline
   - View results as they appear

4. **Review Results**
   - **Research Plan**: AI-generated roadmap
   - **Search Information**: Retrieved sources
   - **Top-3 Chunks**: Most relevant excerpts with scores
   - **Analysis**: Key insights and patterns
   - **Statistics**: Visual data representation
   - **Verification**: Fact-checking results
   - **Report**: Complete research document

5. **Download Report**
   - Click "Download Report" button
   - Saves as Markdown (.md) file

---

## Advanced Features

### 1. WebSocket Real-Time Streaming

Watch research progress in real-time as each agent completes its work:

```
Pipeline Progress:
┌─────────┐   ┌─────────┐   ┌─────────┐
│ Planning│──▶│ Search  │──▶│ Reading │
│    ✓    │   │    ⟳    │   │         │
└─────────┘   └─────────┘   └─────────┘
```

### 2. RAG Top-K Retrieval

Semantic search automatically finds the 3 most relevant chunks:

```
Chunk 1: Score 0.94 (Highly Relevant)
"AI in healthcare has shown promising results in diagnostics..."

Chunk 2: Score 0.89 (Good Relevance)  
"Machine learning models can predict patient outcomes..."

Chunk 3: Score 0.85 (Acceptable Relevance)
"Healthcare providers are adopting AI tools for efficiency..."
```

### 3. Fact Verification

Automatic credibility scoring:
- **85-100%**: Highly reliable
- **70-84%**: Good reliability
- **50-69%**: Moderate reliability
- **<50%**: Needs more verification

### 4. System Logs

View real-time agent activity:
```
[Planner] Analyzing request: AI in Healthcare
[Planner] Plan created: 3 sub-questions
[Searcher] Searching for 3 items...
[Searcher] Found 5 sources and 3 images
[Reader] Ingesting documents...
[Reader] Indexing complete. Retrieving Top-3...
```

---

## Research Examples

### Example 1: Technology Research

**Topic**: "Quantum Computing Applications"

**What Happens**:
1. Planner breaks into:
   - Current quantum computing capabilities
   - Industry applications
   - Future developments

2. Searcher finds:
   - Academic papers on quantum algorithms
   - Industry reports from IBM, Google
   - News articles on recent breakthroughs

3. RAG retrieves:
   - Technical details on qubit systems
   - Use cases in cryptography
   - Performance comparisons

**Expected Report Sections**:
- Introduction to quantum computing
- Current state of technology
- Applications in various industries
- Challenges and limitations
- Future outlook
- References

**Time**: ~3 minutes

---

### Example 2: Business Analysis

**Topic**: "Impact of Remote Work on Productivity"

**What Happens**:
1. Planner creates:
   - Productivity metrics in remote work
   - Tools and technologies enabling remote work
   - Challenges and solutions

2. Searcher retrieves:
   - Business case studies
   - Statistical research papers
   - Company reports (Microsoft, Slack, etc.)

3. Analysis extracts:
   - Productivity statistics
   - Tool adoption rates
   - Employee satisfaction data

**Expected Statistics**:
- "Productivity increase: 13%"
- "Remote work adoption: 67%"
- "Tool usage growth: 145%"

**Time**: ~2.5 minutes

---

### Example 3: Scientific Research

**Topic**: "CRISPR Gene Editing Ethics"

**What Happens**:
1. Planner focuses on:
   - CRISPR technology overview
   - Ethical considerations
   - Regulatory landscape

2. Searcher finds:
   - Scientific journals (Nature, Science)
   - Bioethics publications
   - Regulatory documents

3. Verification checks:
   - Claims about CRISPR capabilities
   - Ethical arguments from multiple sources
   - Regulatory facts

**Credibility Score**: 85-95% (scientific sources)

**Time**: ~4 minutes

---

### Example 4: Market Research

**Topic**: "Electric Vehicle Market Trends 2024"

**What Happens**:
1. Planner examines:
   - Current market size
   - Key players and competitors
   - Growth projections

2. Searcher retrieves:
   - Market research reports
   - Company financials
   - Industry news

3. Statistics generated:
   - Market size ($X billion)
   - Growth rate (Y%)
   - Market share by company

**Visual Charts**: Yes (market size, growth trends)

**Time**: ~3 minutes

---

## API Usage

### REST API

**Endpoint**: `POST /research`

**Request**:
```python
import requests

response = requests.post(
    "http://localhost:8000/research",
    json={
        "task": "Blockchain in Supply Chain",
        "depth": "standard"
    }
)

result = response.json()
print(result['final_paper'])
```

**Response Structure**:
```json
{
  "project_scope": {
    "plan": ["Sub-question 1", "Sub-question 2", "Sub-question 3"]
  },
  "literature_review": ["Source 1 content", "Source 2 content"],
  "retrieved_chunks": [
    {
      "text": "Chunk content...",
      "source": "document.pdf",
      "score": 0.92
    }
  ],
  "architecture_design": "Analysis summary...",
  "statistics": [
    {"label": "Metric Name", "value": 123}
  ],
  "images": ["url1", "url2"],
  "evaluation_metrics": {
    "overall_credibility_score": 85,
    "verified_claims": [...],
    "unverified_claims": [...]
  },
  "final_paper": "# Research Report...",
  "logs": ["Log entry 1", "Log entry 2"]
}
```

---

### WebSocket API

**Endpoint**: `ws://localhost:8000/ws/research`

**JavaScript Example**:
```javascript
const ws = new WebSocket('ws://localhost:8000/ws/research');

ws.onopen = () => {
    // Send research task
    ws.send(JSON.stringify({
        task: "Machine Learning in Finance"
    }));
};

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    
    switch(data.type) {
        case 'status':
            console.log('Status:', data.message);
            break;
            
        case 'phase_update':
            console.log('Phase:', data.phase);
            console.log('Data:', data.data);
            updateUI(data);
            break;
            
        case 'complete':
            console.log('Research complete!');
            ws.close();
            break;
            
        case 'error':
            console.error('Error:', data.message);
            break;
    }
};
```

**Python Example**:
```python
import asyncio
import websockets
import json

async def research():
    uri = "ws://localhost:8000/ws/research"
    
    async with websockets.connect(uri) as websocket:
        # Send task
        await websocket.send(json.dumps({
            "task": "Neural Networks in Computer Vision"
        }))
        
        # Receive updates
        async for message in websocket:
            data = json.loads(message)
            
            if data['type'] == 'phase_update':
                print(f"Phase: {data['phase']}")
                print(f"Logs: {data['logs']}")
            
            elif data['type'] == 'complete':
                print("Research complete!")
                break

asyncio.run(research())
```

---

## Customization

### Adjust Top-K Value

Edit `backend/app/agents/reader.py`:
```python
# Change from 3 to 5
top_k = RAGService.query(task, n_results=5)
```

### Change LLM Model

Edit agent files (e.g., `new_planner.py`):
```python
# Use GPT-4 Turbo
model = ChatOpenAI(model="gpt-4-turbo", temperature=0)

# Use GPT-3.5 (faster, cheaper)
model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
```

### Modify Temperature (Creativity)

```python
# More creative (0.7-1.0)
model = ChatOpenAI(model="gpt-4o", temperature=0.8)

# More deterministic (0.0-0.3)
model = ChatOpenAI(model="gpt-4o", temperature=0.1)
```

### Add Custom Search Sources

Edit `backend/app/agents/searcher.py`:
```python
# Add arXiv search
from langchain_community.tools.arxiv import ArxivQueryRun

arxiv = ArxivQueryRun()
results = arxiv.run(query)
```

### Customize Report Template

Edit `backend/app/agents/new_reporter.py`:
```python
system_prompt = """You are a Senior Research Writer.

Generate a report with these sections:
1. Executive Summary
2. Background
3. Key Findings
4. Recommendations
5. Conclusion
6. References

Use formal academic tone.
"""
```

---

## Tips & Best Practices

### 1. Writing Good Research Topics

**Good Topics**:
- ✅ "Impact of AI on Healthcare Diagnostics"
- ✅ "Renewable Energy Trends in Europe 2024"
- ✅ "Blockchain Applications in Supply Chain Management"
- ✅ "Neural Networks for Natural Language Processing"

**Poor Topics**:
- ❌ "AI" (too broad)
- ❌ "What is machine learning?" (too simple)
- ❌ "Best pizza restaurants" (not research-worthy)
- ❌ "asdfjkl;asdf" (nonsensical)

**Best Practices**:
- Be specific but not too narrow
- Include context (industry, year, region)
- Focus on impact, trends, or comparisons
- Avoid subjective questions

### 2. Choosing Research Depth

| Depth | Best For | Time | Output |
|-------|----------|------|--------|
| **Standard** | Quick overviews, basic questions | 2-3 min | 800-1200 words |
| **Deep** | Comprehensive analysis, business reports | 3-5 min | 1500-2500 words |
| **Comprehensive** | Academic research, detailed studies | 5-10 min | 3000-5000 words |

### 3. Interpreting Results

**Top-K Chunk Scores**:
- **0.90-1.00**: Highly relevant, use as primary source
- **0.80-0.89**: Good relevance, supporting evidence
- **0.70-0.79**: Moderate relevance, additional context
- **<0.70**: Low relevance, verify carefully

**Credibility Scores**:
- **>90%**: Trust the findings
- **80-90%**: Generally reliable
- **70-79%**: Cross-check important claims
- **<70%**: Treat as preliminary, needs verification

### 4. Working with Reports

**Markdown Format**:
Reports are generated in Markdown for easy conversion:
- Copy to Notion, Obsidian, Roam
- Convert to PDF with Pandoc
- Upload to GitHub as documentation
- Import to Medium, Dev.to

**Citation Management**:
- Sources listed in References section
- URLs provided for online sources
- Document names for uploaded files

---

## Troubleshooting

### Problem: "Research stuck at Planning phase"

**Possible Causes**:
1. OpenAI API key invalid
2. API rate limit reached
3. Network connectivity issues

**Solutions**:
```bash
# Check .env file
cat .env | grep OPENAI_API_KEY

# Test API key
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer $OPENAI_API_KEY"

# Check backend logs for errors
```

---

### Problem: "No chunks retrieved" or "Empty Top-K"

**Possible Causes**:
1. ChromaDB not initialized
2. Search returned no results
3. Embedding model failed

**Solutions**:
```bash
# Delete and recreate ChromaDB
rm -rf chroma_db/
mkdir chroma_db

# Restart backend
# ChromaDB will reinitialize
```

---

### Problem: "WebSocket connection failed"

**Possible Causes**:
1. Backend not running
2. Port 8000 blocked
3. CORS issues

**Solutions**:
```bash
# Check if backend is running
curl http://localhost:8000/health

# Check port availability
netstat -an | grep 8000

# Test WebSocket with curl
curl -i -N \
  -H "Connection: Upgrade" \
  -H "Upgrade: websocket" \
  -H "Sec-WebSocket-Version: 13" \
  -H "Sec-WebSocket-Key: test" \
  http://localhost:8000/ws/research
```

---

### Problem: "Frontend not loading"

**Possible Causes**:
1. Node dependencies not installed
2. Port 3000 in use
3. Build errors

**Solutions**:
```bash
cd frontend-next

# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install

# Check for errors
npm run dev

# Use different port
PORT=3001 npm run dev
```

---

### Problem: "Slow performance"

**Optimization Tips**:

1. **Use GPT-3.5 instead of GPT-4**:
```python
model = ChatOpenAI(model="gpt-3.5-turbo")
```

2. **Reduce embedding model size**:
```python
# Use smaller model
embedding_model = "all-MiniLM-L6-v2"  # 384 dimensions
# Instead of
embedding_model = "all-mpnet-base-v2"  # 768 dimensions
```

3. **Cache search results**:
```python
from functools import lru_cache

@lru_cache(maxsize=100)
def search_cached(query: str):
    return tavily_search(query)
```

4. **Parallel API calls** (Future):
```python
results = await asyncio.gather(
    agent1(state),
    agent2(state),
    agent3(state)
)
```

---

### Problem: "Running out of tokens"

**Solutions**:

1. **Increase max_tokens**:
```python
model = ChatOpenAI(model="gpt-4o", max_tokens=4000)
```

2. **Summarize long documents**:
```python
if len(document) > 10000:
    document = summarize(document)
```

3. **Use streaming**:
```python
async for chunk in model.astream(prompt):
    await websocket.send(chunk)
```

---

## Getting Help

### Resources

- **README.md**: Complete setup and features guide
- **ARCHITECTURE.md**: Technical implementation details
- **API Docs**: http://localhost:8000/docs
- **Test Script**: `python test_api.py`

### Support Channels

- **GitHub Issues**: Report bugs and request features
- **Discussions**: Ask questions and share ideas
- **Email**: For private inquiries

### Useful Commands

```bash
# View backend logs
tail -f backend.log

# Test API health
curl http://localhost:8000/health

# Run comprehensive tests
python test_api.py

# Check Python dependencies
pip list | grep langchain

# Check frontend dependencies
cd frontend-next && npm list
```

---

<div align="center">

**Happy Researching! 🚀**

If you find this tool useful, please ⭐ star the repository!

</div>
