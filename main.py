from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from src.agent.graph import agent_graph
import gradio as gr

load_dotenv()

app = agent_graph()

def chat_interface(message, history):
    try:

        config = {"configurable": {"thread_id": "1"}}
        
    
        input_message = HumanMessage(content=message)
        
        result = app.invoke(
            {"messages": [input_message]}, 
            config=config
        )
        
    
        return result["messages"][-1].content

    except Exception as e:
        return str(e)

if __name__ == "__main__":
    gr.ChatInterface(
        fn=chat_interface,
        title="Web Research Agent",
        description="Search & Scrape Agent"
    ).launch()