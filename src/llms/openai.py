"""
OpenAI LLM initialization and configuration.
"""

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Using OpenRouter as the provider
llm = ChatOpenAI(
    model="openai/gpt-4o-mini", # Using gpt-4o-mini for better structured output reliability
    openai_api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
    default_headers={
        "HTTP-Referer": "http://localhost:8501", # Required by OpenRouter
        "X-Title": "Adaptive RAG Agent"
    }
)