from typing import List, Optional
from sqlalchemy.orm import Session
from database.question_repository import QuestionRepository
from database import models

from api.schemas import QuestionOut, QuestionOutModel

class QuestionService:
    def __init__(self, session: Session):
        self.repo = QuestionRepository(session)
    
    def list_questions(self) -> List[QuestionOut]:
        questions = self.repo.get_all_questions()
        result = []
        for q in questions:
            result.append(
                QuestionOut(
                    questionId=q.Id,
                    enunciado =q.Enunciado
                )
            )
        return result
    
    def list_questions_model(self) -> List[QuestionOutModel]:
        questions = self.repo.get_all_questions()
        result = []
        for q in questions:
            result.append(
                QuestionOutModel(
                    questionId=q.Id,
                    enunciado =q.Enunciado,
                    respuestaIdeal = q.RespuestaIdeal
                )
            )
        return result