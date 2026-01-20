from sqlalchemy.orm import Session
from sqlalchemy import func, distinct
from typing import List, Optional
from database import models

class AttemptRepository:
    def __init__(self, session: Session):
        self.session = session
    
    def create_attempt(self, attempt: models.Attempt) -> models.Attempt:
        self.session.add(attempt)
        self.session.commit()
        self.session.refresh(attempt) 
        return attempt