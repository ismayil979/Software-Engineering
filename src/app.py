from fastapi import FastAPI
from dotenv import load_dotenv
import os
import requests

load_dotenv()  # load .env file

app = FastAPI()

API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise ValueError("Missing API_KEY environment variable. Set it in your .env file.")

# ✅ PUT YOUR MODELS LIST RIGHT HERE
MODELS = [
    "openai/gpt-4o-mini",
    "anthropic/claude-3-haiku",
    "meta-llama/llama-3-70b-instruct",
    "mistralai/mixtral-8x7b"
]

@app.get("/ask")
def ask_llms():
    query = "Explain quantum computing in simple terms"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "HTTP-Referer": "http://localhost",
        "X-Title": "Multi-LLM Router"
    }

    responses = {}

    for model in MODELS:
        payload = {
            "model": model,
            "messages": [
                {"role": "user", "content": query}
            ]
        }

        r = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            json=payload,
            headers=headers
        )

        if r.status_code == 200:
            responses[model] = r.json()["choices"][0]["message"]["content"]
        else:
            responses[model] = f"Error: {r.text}"

    return responses