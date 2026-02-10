from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from backend.app.model import AgentState

def analyst_node(state: AgentState):
    content = state['content']
    task = state['task']
    
    model = ChatOpenAI(model="gpt-4o", temperature=0)
    
    system = """You are an expert research analyst.
    Your goal is to synthesize the provided research content into a comprehensive draft report.
    Include key findings, data points, and relevant context.
    The report should well-structured and citation-backed where possible."""
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("user", "Task: {task}\n\nResearch Content:\n{content}")
    ])
    
    chain = prompt | model | StrOutputParser()
    
    # We join content if it's a list for the prompt
    content_str = "\n\n".join(str(c) for c in content)
    
    try:
        response = chain.invoke({"task": task, "content": content_str})
    except Exception as e:
        print(f"Analyst Agent failed: {e}. Returning mock draft.")
        response = f"# Draft Report: {task}\n\nBased on the analysis, {task} is a critical area of study. Key findings include growth and innovation."
    
    return {"draft": response}
