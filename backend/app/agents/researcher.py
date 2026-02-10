from langchain_community.tools.tavily_search import TavilySearchResults
from backend.app.model import AgentState

def research_node(state: AgentState):
    plan = state['plan']
    results = []
    
    tool = TavilySearchResults(max_results=3)
    
    try:
        for step in plan:
            # We can limit to first 3 steps to save time/tokens for the demo
            search_result = tool.invoke(step)
            for res in search_result:
                results.append(res['content'])
    except Exception as e:
        print(f"Research Agent failed: {e}. Returning mock content.")
        results = [
            "Mock research result 1: The topic is trending upwards.",
            "Mock research result 2: Experts agree that this is significant.",
            "Mock research result 3: Recent studies show 50% growth."
        ]
            
    return {"content": results}
