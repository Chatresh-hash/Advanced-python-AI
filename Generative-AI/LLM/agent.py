import os


from langchain_ollama import ChatOllama
from langchain_core.products import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

def get_rag_answer(question: str) -> str:
    # Choose the model.
    model= os.getenv("OLLAMA_MODEL", "llama2")