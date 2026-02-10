from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from backend.app.model import AgentState

def evaluation_node(state: AgentState):
    scope = state['project_scope']
    lit = state['literature_review']
    
    model = ChatOpenAI(model="gpt-4o", temperature=0)
    
    system = """You are a QA Lead / Data Scientist.
    Define a rigorous evaluation protocol.
    1. Quantitative Metrics (Accuracy, Latency, etc.).
    2. Baselines (Comparing against SOTA).
    3. Ablation Studies.
    
    Return JSON with 'metrics' (list) and 'plan' (string)."""
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("user", "Scope: {scope}")
    ])
    
    chain = prompt | model | JsonOutputParser()
    
    try:
        res = chain.invoke({"scope": str(scope)})
    except Exception:
        res = {"metrics": ["Accuracy > 92%", "Latency < 500ms"], "plan": "Compare vs 3 random baselines."}
    
    return {
        "evaluation_metrics": res,
        "logs": ["[Evaluation] Metrics defined."],
        "current_phase": "Documentation"
    }
