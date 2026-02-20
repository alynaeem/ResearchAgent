from src.tools.scrape import scrape_website
from src.tools.google_search import google_search
from src.state.state import AgentState
#from src.tools.long_term_memory import save_memory, retrieve_memory

from langchain_core.tools import tool
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage
from langgraph.prebuilt import ToolNode

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    temperature = 0.1,
)

tools = [
    google_search,
    scrape_website,
   # save_memory,
   #retrieve_memory

]

bind_with_llm = llm.bind_tools(tools)


def call_model(state: AgentState) -> AgentState:

    messages = state["messages"]

    system_message = SystemMessage(
        content = 

        """
        You are an expert agent that answers queries using the provided tools
        use google_search to find webpages and then use scrape_website to read its content.

        """

    )
    message_for_llm = [system_message] + messages
    response = bind_with_llm.invoke(message_for_llm)
    return {"messages": [response]}
    
tool_node = ToolNode(tools)

