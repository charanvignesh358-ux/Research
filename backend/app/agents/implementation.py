from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from backend.app.model import AgentState

def implementation_node(state: AgentState):
    design = state['architecture_design']
    
    model = ChatOpenAI(model="gpt-4o", temperature=0)
    
    # In a real tool, this would write files. For this demo, we generate snippets.
    system = """You are a Senior Developer.
    Based on the architecture, generate key implementation code snippets.
    Focus on the "Novelty" aspect.
    
    Format output as Markdown code blocks."""
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("user", "Architecture: {design}")
    ])
    
    chain = prompt | model | StrOutputParser()
    try:
        code = chain.invoke({"design": design})
    except Exception:
        code = "```python\n# Mock Implementation\ndef build_blockchain():\n    pass\n```"
    
    return {
        "prototype_code": [code],
        "logs": ["[Implementation] Prototype structure generated."],
        "current_phase": "Evaluation Rigor"
    }
