from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from backend.app.model import AgentState

def editor_node(state: AgentState):
    draft = state['draft']
    critique = state['critique']
    task = state['task']
    
    model = ChatOpenAI(model="gpt-4o", temperature=0)
    
    system = """You are a senior editor.
    Your goal is to produce the final research report based on the draft and the critique.
    Address the critique points and polish the writing.
    The final output should be in Markdown format, ready for publication."""
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        ("user", "Task: {task}\n\nDraft:\n{draft}\n\nCritique:\n{critique}")
    ])
    
    chain = prompt | model | StrOutputParser()
    
    try:
        response = chain.invoke({"task": task, "draft": draft, "critique": critique})
    except Exception as e:
        print(f"Editor Agent failed: {e}. Returning mock final report.")
        response = f"# Final Report: {task}\n\n## Executive Summary\n{task} is an evolving field.\n\n## Key Findings\n- Trend 1: AI Integration\n- Trend 2: Market Growth\n\n## Conclusion\nFurther research is recommended.\n\n*(Note: This is a mock report because API keys were missing or invalid)*"
    
    # Updating content with final report or just returning it? 
    # The state has 'content' which was research. Let's add 'report' to state in model.py or just use a new key.
    # The model.py had 'draft' and 'critique', but not 'report', 
    # wait model.py has 'content: List[str]'.
    # I should update model.py to have 'final_report' or just use 'draft' as the evolving doc.
    # But for clarity let's just return it as 'draft' (updates draft) or 'final_report'.
    # Let's assume the state has 'report' key or we update 'draft'.
    
    # Let's return a key 'report' but I need to make sure model.py has it.
    # I'll update model.py in a sec or just use 'draft' as the final one.
    # The implementation plan had 'Report View' reading final result.
    
    # I'll use 'draft' as the final report for now to save complexity, 
    # or better, add 'report' to the return and I will update model.py if needed.
    # Actually, model.py defined: task, plan, draft, critique, content, revision_number, max_revisions, messages.
    # It does NOT have 'report'.
    # So I will return 'draft' as the polished version.
    
    return {"draft": response}
