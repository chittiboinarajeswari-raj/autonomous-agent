from langsmith import traceable
from src.tools.file_system import delegate_to_search, delegate_to_summarizer

@traceable(name="Supervisor_Workflow")
def supervisor_agent(state: dict):
    if not state.get("todos"):
        # The plan now involves two specialized agents
        state["todos"] = ["Web_Search", "Deep_Summarize", "Final_Review"]
        return state

    current_task = state["todos"][0]

    if current_task == "Web_Search":
        # Delegate to the Search specialist
        query = state.get("input", "Latest AI trends")
        msg = delegate_to_search(state, query)
        state["combined_summary"] = msg
        state["todos"].pop(0)
        
    elif current_task == "Deep_Summarize":
        # Delegate to the Groq specialist
        report = delegate_to_summarizer(state)
        state["combined_summary"] = report
        state["todos"].pop(0)
        
    elif current_task == "Final_Review":
        state["combined_summary"] = "Research and Summarization complete via sub-agents."
        state["todos"].pop(0)
        
    return state