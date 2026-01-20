from sqlalchemy.orm import Session
from sqlalchemy import func, distinct
from typing import List, Optional
from database import models

class AnswerRepository:
    def __init__(self, session: Session):
        self.session = session
    
    def create_answer(self, answer: models.Answer) -> models.Answer:
        self.session.add(answer)
        self.session.commit()
        self.session.refresh(answer) 
        return answer