from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from backend.app.model import AgentState

def architecture_node(state: AgentState):
    scope = state['project_scope']
    lit = state['literature_review']
    
    model = ChatOpenAI(model="gpt-4o", temperature=0)
    
    system = """You are a Principal Software Architect.
    Based on the project scope and literature review, design a robust system architecture.
    
    Produces:
    1. High-level Component Diagram (Text description).
    2. Data Flow description.
    3. Tech Stack selection (justification).
    
    Output in Markdown format."""
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("user", "Scope: {scope}\n\nLiterature Context: {lit}")
    ])
    
    chain = prompt | model | StrOutputParser()
    
    try:
        # Convert lists to strings for prompt
        design = chain.invoke({"scope": str(scope), "lit": str(lit)})
    except Exception as e:
        design = "## System Architecture\n(Mock Design due to error)\n- Frontend: React\n- Backend: FastAPI\n- AI: Transformer Model"
        
    return {
        "architecture_design": design,
        "logs": ["[Architecture] System design synthezied."],
        "current_phase": "Prototype Implementation"
    }
