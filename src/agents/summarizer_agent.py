from langsmith import traceable
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
import os

@traceable(name="Summarizer_SubAgent")
def summarizer_agent(content: str) -> str:
    """
    Performs detailed research summarization using Groq.
    """
    # Initialize Groq (ensure GROQ_API_KEY is in your .env file)
    llm = ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.1
    )
    
    messages = [
        SystemMessage(content="""You are an expert Research Assistant. 
        Analyze the provided research notes in detail. 
        1. Extract the core thesis.
        2. Identify technical components.
        3. List potential future work.
        Provide a structured, comprehensive report."""),
        HumanMessage(content=f"Research Data to Analyze: {content}")
    ]
    
    response = llm.invoke(messages)
    return response.content