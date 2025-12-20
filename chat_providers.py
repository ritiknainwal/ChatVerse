import requests
from config import config

def ollama_response(messages):
    url = "http://localhost:11434/api/chat"
    payload = {
        "model": config.OLLAMA_MODEL,
        "messages": messages,
        "stream": False
    }
    response = requests.post(url, json=payload, timeout=120)
    response.raise_for_status()
    return response.json()["message"]["content"]

def get_llm_response(messages):
    try:
        return ollama_response(messages)
    except Exception as e:
        return f"LLM Error: {e}"
