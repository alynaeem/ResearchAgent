"""All logic in this module has been commented out intentionally.
The original implementation is preserved below as comments for reference.
"""

# import os
# from langchain_community.vectorstores import FAISS
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_core.tools import tool

# path = "memory.faiss"

# def embedding():
#     return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# def get_vectorstore():
#     embeddings = embedding()
#     if os.path.exists(path):
#         return FAISS.load_local(path, embeddings, allow_dangerous_deserialization=True)
#     else:
#         return FAISS.from_texts(["memory created"], embeddings)

# @tool
# def save_memory(text: str):
#     """
#         Use this to store personal information about the user.
#         e.g., name, preferences, important events, etc. 
#     """
#     
#     try:
#         vector_store = get_vectorstore()
#         vector_store.add_texts([text])
#         vector_store.save_local(path)
#     except Exception as e:  
#         return f"Error while saving memory: ({e})"

# @tool
# def retrieve_memory(query: str):
#     """Use the to retrieve information about user"""
#     try:
#         vector_store = get_vectorstore()
#         results = vector_store.similarity_search(query, k=5)
#         content_list = []
#         for res in results:
#             content_list.append(res.page_content)
#             return " ".join(content_list)
#     except Exception as e:
#         return f"Error while retrieving memory: ({e})"

