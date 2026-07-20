"""
Multi-Agent AI Customer Support Assistant — FastAPI Entry Point
"""

import os
from typing import Any, Dict

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.agents.orchestrator import handle_query as run_orchestrator
from backend.database.mongo import get_history, save_message

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

app = FastAPI(
    title="TechMart Customer Support AI",
    description="Multi-Agent RAG-powered customer support assistant",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    session_id: str
    message: str


@app.get("/")
async def root() -> Dict[str, Any]:
    return {"status": "ok", "message": "TechMart Customer Support AI is running"}


@app.get("/health")
async def health_check() -> Dict[str, Any]:
    return {"status": "healthy"}


@app.post("/chat")
async def chat(request: ChatRequest) -> Dict[str, Any]:
    result = run_orchestrator(request.message)
    stored = save_message(
        session_id=request.session_id,
        message=request.message,
        response=result["response"],
        agents_used=result["agents_used"],
    )
    return {"response": result["response"], "agents_used": result["agents_used"], "stored": stored}


@app.get("/history/{session_id}")
async def history(session_id: str) -> Dict[str, Any]:
    return {"session_id": session_id, "messages": get_history(session_id)}
