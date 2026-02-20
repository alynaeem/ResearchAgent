import requests
from bs4 import BeautifulSoup
from langchain_core.tools import tool

@tool
def scrape_website(url: str) -> str:

    """
    Scrape content of the Webpage

    """

    try:

        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        return soup.get_text()
    
    except Exception as e:
        
        return f"Error while scrapping web {e}"
    