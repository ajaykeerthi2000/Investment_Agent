import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

from langchain_groq import ChatGroq

def get_llm():
    return ChatGroq(model="llama-3.1-8b-instant", groq_api_key=GROQ_API_KEY)
