from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import settings
import os

load_dotenv()

def get_llm():
    llm = ChatGoogleGenerativeAI(
        model=settings.model_name,
        temperature=settings.temperature,
        max_output_tokens=settings.max_tokens,
        google_api_key=settings.gemini_api_key
    )
    return llm