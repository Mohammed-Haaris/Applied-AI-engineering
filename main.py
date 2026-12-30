from fastapi import FastAPI
from pydantic import BaseModel
import ollama


app = FastAPI()

class ChatResponse(BaseModel):
    message:str

@app.get("/health")
def new_function():
    return{
        "messages":"Welcome to new LLM project"
    }

conversation = []

@app.post("/chat")
def chat_ai(request: ChatResponse):

    response=ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": """
                    You are a programming teacher.

                    Your job is to clear the user's programming doubts.

                    Rules:
                    1. Explain concepts in simple language.
                    2. Be honest and direct.
                    3. Give a practical real-world example when useful.
                    4. Focus on programming-related meaning.
                    5. Do not give unrelated information.
                    6. If the question is unclear, ask for clarification.
                    """
            },
            {
                "role":"user",
                "content": request.message
            }
        ]
    )


    return{
        "message":response["message"]["content"]
    }