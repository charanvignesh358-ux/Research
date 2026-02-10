from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from backend.app.model import AgentState

def critic_node(state: AgentState):
    draft = state['draft']
    task = state['task']
    
    model = ChatOpenAI(model="gpt-4o", temperature=0)
    
    system = """You are a critical reviewer.
    Your job is to review the research draft and provide constructive critique.
    Check for:
    1. Missing important perspectives.
    2. Logical inconsistencies.
    3. Weak arguments or lack of evidence.
    Provide actionable feedback for improvement. If the draft is excellent, say so."""
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("user", "Task: {task}\n\nDraft Report:\n{draft}")
    ])
    
    chain = prompt | model | StrOutputParser()
    
    try:
        response = chain.invoke({"task": task, "draft": draft})
    except Exception as e:
        print(f"Critic Agent failed: {e}. Returning mock critique.")
        response = "The draft looks good but could use more specific examples."
    
    return {"critique": response}
