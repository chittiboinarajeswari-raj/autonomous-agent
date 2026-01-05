from langsmith import traceable

# Existing VFS tools...
@traceable
def write_file(state: dict, filename: str, content: str) -> str:
    state["files"][filename] = content
    return f"File '{filename}' written."

# NEW: Delegation to Search Agent
@traceable
def delegate_to_search(state: dict, query: str) -> str:
    """
    Delegation Tool: Triggers the Search Sub-Agent and saves results to VFS.
    """
    from src.agents.search_agent import search_agent
    
    search_results = search_agent(query)
    state["files"]["research_notes.txt"] = search_results
    return "Web search complete. Data saved to research_notes.txt."

# Existing Delegation to Summarizer...
@traceable
def delegate_to_summarizer(state: dict) -> str:
    from src.agents.summarizer_agent import summarizer_agent
    raw_data = state["files"].get("research_notes.txt", "No notes found.")
    report = summarizer_agent(raw_data)
    state["files"]["final_report.txt"] = report
    return report