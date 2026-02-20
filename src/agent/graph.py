from pymongo import MongoClient
from langgraph.checkpoint.mongodb import MongoDBSaver 
from langgraph.graph import StateGraph
from langgraph.prebuilt import tools_condition
from src.state.state import AgentState
from src.agent.nodes import call_model, tool_node

MONGO_URI = "mongodb://localhost:27017"

def agent_graph() -> StateGraph:

    client = MongoClient(MONGO_URI)
    
    memory = MongoDBSaver(client=client)

    workflow = StateGraph(AgentState)

    workflow.add_node("agent", call_model)
    workflow.add_node("tools", tool_node)

    workflow.set_entry_point("agent")
    workflow.add_edge("tools", "agent")
    workflow.add_conditional_edges(
        "agent",           
        tools_condition    
    )
    
    graph = workflow.compile(checkpointer=memory)
    
    return graph