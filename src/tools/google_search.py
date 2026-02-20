from langchain_google_community import GoogleSearchAPIWrapper
from langchain_core.tools import tool

@tool
def google_search(query: str) -> str:

    """Perform google search"""

    try:
        search = GoogleSearchAPIWrapper()
        results = search.run(query)
        return results
    
    except Exception as e:
        
        return f"Error while performing google search: ({e})"
    

