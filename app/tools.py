import os
from langchain.tools import tool
from tavily import TavilyClient

# Ensure your API key is set in your environment variables:
# os.environ["TAVILY_API_KEY"] = "tvly-your-api-key"

@tool
def calculator(expression: str) -> str:
    """Evaluate a math expression."""
    try:
        return str(eval(expression))
    except Exception:
        return "Error in calculation"

@tool
def echo(text: str) -> str:
    """Echo back the input text."""
    return f"You said: {text}"

@tool
def search_web(query: str) -> str:
    """Search the web for up-to-date information, news, or facts using the Tavily API."""
    try:
        # Initialize the client. It automatically picks up TAVILY_API_KEY from the environment.
        client = TavilyClient()
        
        # Perform the search. You can adjust max_results as needed.
        response = client.search(query, max_results=3)
        
        # Format the output into a readable string for the LLM
        results_formatted = []
        for result in response.get("results", []):
            title = result.get("title", "No Title")
            content = result.get("content", "No Content")
            results_formatted.append(f"Title: {title}\nContent: {content}")
        
        return "\n\n---\n\n".join(results_formatted) if results_formatted else "No results found."
    
    except Exception as e:
        return f"Error during web search: {e}"

# Combine all tools into your list
TOOLS = [calculator, echo, search_web]