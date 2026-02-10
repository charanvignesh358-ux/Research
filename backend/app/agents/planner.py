from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from backend.app.model import AgentState

def plan_node(state: AgentState):
    messages = state['messages']
    task = state['task']
    
    model = ChatOpenAI(model="gpt-4o", temperature=0)
    
    system = """You are an expert research planner.
    Given a user topic, generate a step-by-step research plan.
    The plan should be a list of specific search queries or actions.
    Return a valid JSON object with a key 'plan' containing a list of strings."""
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("user", "Task: {task}")
    ])
    
    chain = prompt | model | JsonOutputParser()
    
    try:
        response = chain.invoke({"task": task})
        return {"plan": response['plan']}
    except Exception as e:
        print(f"Planner Agent failed: {e}. Returning mock plan.")
        return {"plan": [
            f"search for {task} overview",
            f"search for {task} key trends",
            f"search for {task} statistics"
        ]}
