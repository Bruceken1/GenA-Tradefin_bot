from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

class Query(BaseModel):
    message: str

@app.post("/chat")
def chat(query: Query):
    # System instruction for domain context
    system_prompt = (
        "You are a knowledgeable assistant that answers questions "
        "about trade finance. Explain simply and clearly."
    )

    payload = {
        "model": MODEL,
        "prompt": f"{system_prompt}\nUser: {query.message}\nAssistant:",
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    data = response.json()

    return {"response": data.get("response", "Sorry, I could not process that.")}
