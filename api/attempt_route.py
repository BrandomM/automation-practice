from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db import get_session
from services.attempt_service import AttemptService
from .schemas import AttemptFeedbacktOut, AttemptIn
from typing import List

router = APIRouter(prefix="/attempts", tags=["questions"])

def get_service(session: Session = Depends(get_session)) -> AttemptService:
    return AttemptService(session)

@router.post("/",
            response_model=AttemptFeedbacktOut,
            status_code=status.HTTP_201_CREATED,
            description="Create un nuevo intento"
            )
def create_attempt(payload: AttemptIn, service: AttemptService = Depends(get_service)):
    return service.create_attempt(payload)