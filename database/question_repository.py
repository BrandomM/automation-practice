from sqlalchemy.orm import Session
from sqlalchemy import func, distinct
from typing import List, Optional
from database import models

class QuestionRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all_questions(self) -> List[models.Question]:
        return self.session.query(models.Question).all()