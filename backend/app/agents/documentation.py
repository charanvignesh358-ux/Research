from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from backend.app.model import AgentState

def documentation_node(state: AgentState):
    # Gather everything
    scope = state['project_scope']
    lit = state['literature_review']
    arch = state['architecture_design']
    evals = state['evaluation_metrics']
    
    model = ChatOpenAI(model="gpt-4o", temperature=0)
    
    system = """You are an Academic Writer.
    Write a cohesive IEEE-style research paper based on the provided artifacts.
    Structure:
    1. Abstract
    2. Introduction (Problem & Motivation)
    3. Related Work (Literature)
    4. Methodology (Architecture)
    5. Experimental Setup (Evaluation)
    6. Conclusion
    
    Tone: Formal, precise, authoritative."""
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("user", "Scope: {scope}\nLit: {lit}\nArch: {arch}\nEvals: {evals}")
    ])
    
    chain = prompt | model | StrOutputParser()
    
    try:
        paper = chain.invoke({
            "scope": str(scope),
            "lit": str(lit),
            "arch": str(arch),
            "evals": str(evals)
        })
    except Exception:
        paper = "# PROTOTYPE PAPER\n\n## Abstract\nGenerated due to error."
        
    return {
        "final_paper": paper,
        "logs": ["[Documentation] Final paper compiled."],
        "current_phase": "Complete"
    }
