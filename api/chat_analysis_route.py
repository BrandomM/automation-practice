from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .schemas import ChatAnalysisOut, ChatAnalysisIn
from typing import List
from nlp.chat_analysis import analyze_chat

router = APIRouter(prefix="/chat-analysis", tags=["chat"])


@router.post("/",
            response_model=ChatAnalysisOut,
            status_code=status.HTTP_201_CREATED,
            description="Analiza un chat"
            )
def create_attempt(payload: ChatAnalysisIn):
    response = analyze_chat(payload)
    return response