from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from chatbot import ask_chatbot

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"message": "CyberShield AI Backend is running"}


@app.post("/chat")
def chat(request: ChatRequest):
    print("Received message:", request.message)

    try:
        reply = ask_chatbot(request.message)

        print("Chatbot reply:", reply)

        return {"reply": reply}

    except Exception as e:
        print("CHATBOT ERROR:", repr(e))

        return {
            "error": str(e)
        }