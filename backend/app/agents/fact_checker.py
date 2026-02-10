"""
✅ FACT CHECKER AGENT - Verification and Credibility Scoring
Cross-verifies claims, detects potential hallucinations, and scores source credibility
"""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from backend.app.model import AgentState

def fact_checker_node(state: AgentState):
    """
    Verifies facts and claims by:
    - Cross-referencing retrieved chunks
    - Scoring claim confidence
    - Identifying verified vs unverified claims
    - Assessing source credibility
    """
    
    task = state['task']
    architecture_design = state.get('architecture_design', '')
    retrieved_chunks = state.get('retrieved_chunks', [])
    logs = state.get('logs', [])
    
    logs.append("[Fact Checker] Verifying claims and assessing credibility...")
    
    model = ChatOpenAI(model="gpt-4o", temperature=0.1)
    
    system_prompt = """You are a Fact-Checking Expert and Research Critic.
    
    Review the analysis and source materials to:
    1. Identify key claims made in the analysis
    2. Classify each claim as:
       - VERIFIED: Supported by multiple sources or strong evidence
       - UNVERIFIED: Lacks sufficient supporting evidence
       - NEEDS_REVIEW: Requires additional investigation
    3. Provide confidence scores (0-100%) for each claim
    4. Assess overall source credibility
    
    Return JSON with:
    {
        "verified_claims": [{"claim": "...", "confidence": 95, "supporting_sources": ["source1"]}],
        "unverified_claims": [{"claim": "...", "reason": "insufficient evidence"}],
        "needs_review": [{"claim": "...", "reason": "..."}],
        "overall_credibility_score": 85,
        "credibility_notes": "explanation of scoring"
    }
    """
    
    # Prepare source information
    source_context = "\n\n".join([
        f"Source {i+1}: {chunk['source']} (Relevance: {chunk['score']})\n{chunk['text'][:200]}..."
        for i, chunk in enumerate(retrieved_chunks)
    ])
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("user", "Topic: {task}\n\nAnalysis:\n{analysis}\n\nSource Materials:\n{sources}\n\nVerify the claims.")
    ])
    
    chain = prompt | model | JsonOutputParser()
    
    try:
        verification = chain.invoke({
            "task": task,
            "analysis": architecture_design,
            "sources": source_context
        })
        
        verified = verification.get('verified_claims', [])
        unverified = verification.get('unverified_claims', [])
        needs_review = verification.get('needs_review', [])
        credibility_score = verification.get('overall_credibility_score', 75)
        notes = verification.get('credibility_notes', 'Based on available sources.')
        
        logs.append(f"[Fact Checker] Verified {len(verified)} claims, {len(unverified)} unverified")
        logs.append(f"[Fact Checker] Overall credibility score: {credibility_score}%")
        
        # Format evaluation metrics
        evaluation_metrics = {
            "verified_claims": verified,
            "unverified_claims": unverified,
            "needs_review": needs_review,
            "overall_credibility_score": credibility_score,
            "credibility_notes": notes,
            "total_sources_analyzed": len(retrieved_chunks),
            "avg_source_relevance": round(sum(c['score'] for c in retrieved_chunks) / max(len(retrieved_chunks), 1), 2)
        }
        
        return {
            "evaluation_metrics": evaluation_metrics,
            "logs": logs,
            "current_phase": "Report Generation"
        }
        
    except Exception as e:
        logs.append(f"[Fact Checker] Error during verification: {str(e)}. Using fallback.")
        
        # Fallback verification
        avg_score = sum(c['score'] for c in retrieved_chunks) / max(len(retrieved_chunks), 1)
        credibility = int(avg_score * 100)
        
        fallback_metrics = {
            "verified_claims": [
                {
                    "claim": f"Research on {task} is supported by {len(retrieved_chunks)} sources",
                    "confidence": credibility,
                    "supporting_sources": [c['source'] for c in retrieved_chunks[:2]]
                }
            ],
            "unverified_claims": [
                {
                    "claim": "Some specific details require additional verification",
                    "reason": "Limited source diversity"
                }
            ],
            "needs_review": [],
            "overall_credibility_score": credibility,
            "credibility_notes": f"Based on {len(retrieved_chunks)} sources with average relevance of {round(avg_score, 2)}",
            "total_sources_analyzed": len(retrieved_chunks),
            "avg_source_relevance": round(avg_score, 2)
        }
        
        return {
            "evaluation_metrics": fallback_metrics,
            "logs": logs,
            "current_phase": "Report Generation"
        }
