from langgraph.graph import StateGraph, END
from backend.app.model import AgentState

from backend.app.agents.new_planner import planner_node
from backend.app.agents.searcher import searcher_node
from backend.app.agents.reader import reader_node
from backend.app.agents.new_analyst import analyst_node
from backend.app.agents.fact_checker import fact_checker_node
from backend.app.agents.new_reporter import reporter_node

workflow = StateGraph(AgentState)

# Nodes
workflow.add_node("planner", planner_node)
workflow.add_node("searcher", searcher_node)
workflow.add_node("reader", reader_node)
workflow.add_node("analyst", analyst_node)
workflow.add_node("fact_checker", fact_checker_node)
workflow.add_node("reporter", reporter_node)

# Flow
workflow.set_entry_point("planner")

workflow.add_edge("planner", "searcher")
workflow.add_edge("searcher", "reader")
workflow.add_edge("reader", "analyst")
workflow.add_edge("analyst", "fact_checker")
workflow.add_edge("fact_checker", "reporter")
workflow.add_edge("reporter", END)

graph = workflow.compile()
