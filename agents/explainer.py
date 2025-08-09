# agents/explainer.py
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import os

def explain_python_code(code: str):
    llm = ChatGroq(api_key=os.getenv("GROQ_API_KEY"), model="llama3-70b-8192")
    prompt = f"Please explain the following Python code in simple terms:\n\n{code}"
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content.strip()
