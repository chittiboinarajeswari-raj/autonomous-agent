from langsmith import traceable
from langchain_community.tools.tavily_search import TavilySearchResults
import os

@traceable(name="Web_Search_SubAgent")
def search_agent(query: str):
    """
    Specialized agent to fetch real-time data from the web.
    """
    # Ensure TAVILY_API_KEY is in your .env
    search = TavilySearchResults(max_results=3)
    results = search.invoke({"query": query})
    
    # Format the results into a clean string for the supervisor
    formatted_results = "\n\n".join(
        [f"Source: {r['url']}\nContent: {r['content']}" for r in results]
    )
    return formatted_results