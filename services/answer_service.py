from typing import List, Optional
from sqlalchemy.orm import Session
from database.answer_repository import AnswerRepository
from database import models

from api.schemas import AnswerCreateIn
from nlp.feedback import attempt_feedback
from services.question_service import QuestionService

class AnswerService:
    def __init__(self, session: Session):
        self.repo = AnswerRepository(session)
    
    def create_answer(self,payload:AnswerCreateIn):
        
        
        new_answer = models.Answer(
            Score = payload.score,
            Feedback = payload.feedback,
            Question_id = payload.questionId,
            Attempt_id = payload.attemptId
        )
        
        created_answer =self.repo.create_answer(new_answer)
        
        return created_answer