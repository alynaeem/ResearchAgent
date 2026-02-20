
"""All logic in this module has been commented out intentionally.
The original implementation is preserved below as comments for reference.
"""

# import uuid
# from langchain_core.tools import tool
# from langgraph.store.mongodb import MongoDBStore


# MONGO_URI = "mongodb://localhost:27017"
# DB_NAME = "longterm_mem"

# def get_store():
#     """Opens a fresh connection to the Long-Term Store"""
#     return MongoDBStore.from_conn_string(
#         conn_string=MONGO_URI,
#         db_name=DB_NAME,
#         collection_name="agent_mem"
#     )

# @tool
# def save_memory(text: str):
#     """
#     Use this to save a permanent fact about the user.
#     e.g., "User's name is Ali", "User uses a MacBook".
#     """
#     try:
#         store = get_store()
#         
#         memory_id = str(uuid.uuid4())
#         

#         store.put(
#             namespace=("global", "memories"),
#             key=memory_id,
#             value={"content": text}
#         )
#         
#         return f"Saved to Long-Term Memory: '{text}'"
#     except Exception as e:
#         return f"Error saving memory: {e}"

# @tool
# def retrieve_memory(query: str):
#     """
#     Use this to read ALL stored past memories about the user.
#     """
#     try:
#         store = get_store()
#         

#         memories = store.search(namespace_prefix=("global", "memories"))
#         
#         if not memories:
#             return "No memories found."
#         
#         memory_text = "\n".join([f"- {m.value['content']}" for m in memories])
#         return f"Here is what I know about the user:\n{memory_text}"
#         
#     except Exception as e:
#         return f"Error retrieving memories: {e}"