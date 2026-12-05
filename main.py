from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.response import StreamingResponse 
import ollama

MODEL = "llama3.2:3b"
SYSTEM_PROMPT = "You are a concise, friendly assistant. Keep answers under 3 sentences."

app = FastAPI(title="RAG PDF Chat")


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages += [m.model_dump() for m in req.history]
    messages.append({"role": "user", "content": req.message})

    response = ollama.chat(model=MODEL, messages=messages)
    return ChatResponse(reply=response["message"]["content"])

@app.get("/chat/stream")
def chat_stream(message: str):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": message},
    ]

    def generate():
        for chunk in ollama.chat(model=MODEL, messages=messages, stream=True):
            yield chunk["message"]["content"]

    return StreamingResponse(generate(), media_type="text/plain")