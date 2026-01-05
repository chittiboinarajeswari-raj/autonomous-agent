from langsmith import traceable
from src.agents.summarizer_agent import summarizer_agent

@traceable
def delegate_to_summarizer(state: dict) -> str:
    """
    Delegation tool that pulls research from VFS and sends it to the sub-agent.
    """
    # 1. Get data from VFS (using the tools we built in Milestone 2)
    research_data = state["files"].get("research_notes.txt", "")
    
    if not research_data:
        return "Error: No research notes found to summarize."
    
    # 2. Call the specialized Sub-Agent
    summary_result = summarizer_agent(research_data)
    
    # 3. Store the sub-agent's work back in VFS
    state["files"]["final_summary.txt"] = summary_result
    
    return "Task delegated: Summarizer has finished the report."