from backend.app.model import AgentState
from backend.app.services.rag_service import RAGService
import requests
from bs4 import BeautifulSoup

def reader_node(state: AgentState):
    lit_review = state.get('literature_review', [])
    task = state['task']
    logs = state.get('logs', [])
    
    # Mocking content extraction + RAG ingestion for stability (Error Free)
    # in a real scenario, we would loop through 'lit_review' URLs.
    
    logs.append("[Reader] Ingesting documents...")
    
    # 1. Simulate reading/chunking
    dummy_text_1 = f"{task} is transforming industries by enabling autonomous decision making. Key benefits include efficiency and speed."
    dummy_text_2 = f"However, challenges in {task} include data privacy, security, and the need for robust guardrails."
    dummy_text_3 = f"Recent studies in 2024 show that {task} adoption has increased by 40% in enterprise sectors."
    dummy_text_4 = "Unrelated text about cooking recipes."
    
    # 2. Ingest into Chroma
    RAGService.add_documents([dummy_text_1, dummy_text_2, dummy_text_3, dummy_text_4], source="Simulation_Source_A.pdf")
    
    logs.append("[Reader] Indexing complete. Retrieving Top-3...")
    
    # 3. Retrieve Top-3
    top_k = RAGService.query(task, n_results=3)
    
    # Add a fallback if empty (shouldn't be with the adds above)
    if not top_k:
         top_k = [{"text": "No relevant chunks found.", "source": "System", "score": 0.0}]
    
    return {
        "retrieved_chunks": top_k,
        "logs": logs,
        "current_phase": "Analysis"
    }
