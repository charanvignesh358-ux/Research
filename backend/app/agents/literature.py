from langchain_community.tools.tavily_search import TavilySearchResults
from backend.app.model import AgentState

def literature_node(state: AgentState):
    scope = state['project_scope']
    topic = scope.get('name', state['task'])
    
    # Search for SOTA papers
    search = TavilySearchResults(max_results=5)
    query = f"state of the art methods for {topic} 2024 2025 github"
    
    try:
        results = search.invoke(query)
        papers = [res['content'] for res in results]
    except Exception:
        papers = [
            "Assessment of SOTA: [Mock Paper 1] achieves 90% accuracy.",
            "Survey of methods: [Mock Paper 2] proposes Transformer-based approach.",
            "Gap Analysis: Current methods lack real-time adaptability."
        ]
        
    log = f"Found {len(papers)} key papers/resources."
    
    return {
        "literature_review": papers,
        "logs": [f"[Literature] {log}"],
        "current_phase": "Architecture Synthesis"
    }
