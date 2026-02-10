from typing import List, Dict, TypedDict, Annotated, Any
from langchain_core.messages import BaseMessage
import operator

class AgentState(TypedDict):
    task: str
    
    # Reasoning & Logs
    logs: Annotated[List[str], operator.add]
    current_phase: str
    
    # Artifacts
    project_scope: Dict[str, Any]      # Novelty, stats, plan
    literature_review: List[str]       # SOTA papers, gaps (Search Results)
    retrieved_chunks: List[Dict]       # RAG Chunks (Top-3)
    architecture_design: str           # Analysis / System Design
    statistics: List[Dict]             # Data for Graphs [{"label": str, "value": int/float}]
    images: List[str]                  # Image URLs
    prototype_code: List[str]          # (Optional)
    evaluation_metrics: Dict[str, Any] # Verification Results
    final_paper: str                   # Report
    
    # State
    messages: Annotated[List[BaseMessage], operator.add]
