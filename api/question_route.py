from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db import get_session
from services.question_service import QuestionService
from .schemas import QuestionOut
from typing import List

router = APIRouter(prefix="/questions", tags=["questions"])

def get_service(session: Session = Depends(get_session)) -> QuestionService:
    return QuestionService(session)

@router.get("/",
            response_model=List[QuestionOut],
            description="Listar preguntas"
            )
def list_questions(service: QuestionService = Depends(get_service)):
    return service.list_questions()