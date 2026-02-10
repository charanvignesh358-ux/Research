from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from backend.app.model import AgentState

def planner_node(state: AgentState):
    task = state['task']
    logs = state.get('logs', [])
    
    logs.append(f"[Planner] Analyzing request: {task}")
    
    model = ChatOpenAI(model="gpt-4o", temperature=0)
    
    system = """You are a Research Planner.
    Break down the topic into 3 key sub-questions to research.
    Return JSON with key 'plan' (list of strings)."""
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("user", "Topic: {task}")
    ])
    
    chain = prompt | model | JsonOutputParser()
    
    try:
        res = chain.invoke({"task": task})
        plan = res['plan']
    except:
        plan = [f"History of {task}", f"Current state of {task}", f"Future of {task}"]
        
    logs.append(f"[Planner] Plan created: {plan}")
    
    return {
        "project_scope": {"plan": plan},
        "logs": logs,
        "current_phase": "Search"
    }
