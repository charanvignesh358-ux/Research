from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from backend.app.model import AgentState
import json

def scoping_node(state: AgentState):
    task = state['task']
    
    # 1. Tree of Thoughts: Generate 3 formulations
    model = ChatOpenAI(model="gpt-4o", temperature=0.7)
    
    system_tot = """You are an expert Research Planner using Tree-of-Thoughts reasoning.
    Your goal: Analyze the user's request and generate 3 distinct project formulations.
    
    For each formulation:
    1. Define the Core Innovation (Novelty).
    2. Assess Feasibility (Can it be built in 48h?).
    3. Estimate Technical Complexity (1-10).
    4. Predict Impact (Academic/Real-world).
    
    Return a JSON object with a key 'formulations' containing these 3 options."""
    
    prompt_tot = ChatPromptTemplate.from_messages([
        ("system", system_tot),
        ("user", "Project Idea: {task}")
    ])
    
    chain_tot = prompt_tot | model | JsonOutputParser()
    try:
        tot_result = chain_tot.invoke({"task": task})
        options = tot_result.get('formulations', [])
    except Exception as e:
        print(f"Scoping ToT failed: {e}")
        options = [{"name": "Fallback Plan", "novelty": "Low", "feasibility": "High"}]
        
    # 2. Self-Critique & Selection
    # For this agentic demo, we will simulate the selection of the best option 
    # based on the highest 'Impact' * 'Feasibility' score implied.
    # In a full ToT, we'd have a separate prompt score them. 
    # Let's simple pick the first one or the "most balanced" one for now.
    
    selected_scope = options[0] if options else {}
    
    log = f"Generated {len(options)} formulations. Selected: {selected_scope.get('name', 'Unknown')}"
    
    return {
        "project_scope": selected_scope,
        "logs": [f"[Scoping] {log}"],
        "current_phase": "Literature Review"
    }
