from fastapi import FastAPI
from pydantic import BaseModel
from app.agent import route_command

app = FastAPI(title="JARVIS AI")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
async def root():
    return {"status": "JARVIS is online"}


@app.post("/api/chat")
async def chat(request: ChatRequest):
    reply = route_command(request.message)
    return {"reply": reply}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
