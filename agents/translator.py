# agents/translator.py
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import os

def translate_to_python(chinese_instruction):
    llm = ChatGroq(api_key=os.getenv("GROQ_API_KEY"), model="llama3-70b-8192")
    prompt = f"将以下中文编程指令翻译成 Python 代码，只返回代码，不要加解释:\n\n{chinese_instruction}"
    response = llm.invoke([HumanMessage(content=prompt)])
    
    print("Translated Code:", response.content.strip())  # Add this
    return response.content.strip()

