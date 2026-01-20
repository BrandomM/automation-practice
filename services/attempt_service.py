from typing import List, Optional
from sqlalchemy.orm import Session
from database.attempt_repository import AttemptRepository
from database import models

from api.schemas import AttemptIn, AttemptFeedbacktOut
from nlp.feedback import attempt_feedback
from services.question_service import QuestionService

class AttemptService:
    def __init__(self, session: Session):
        self.repo = AttemptRepository(session)
        self.questionService = QuestionService(session)
    
    def create_attempt(self,payload:AttemptIn):
        
        
        new_attempt =models.Attempt(
            User_id=payload.userId
        )
        
        created_attempt =self.repo.create_attempt(new_attempt)
        
        
        question_list = self.questionService.list_questions_model()
        
        #payload.answerList
        #questionId, answerText
    
        answer_list = []
        for q in question_list:
            answer = {
                "questionId": q.questionId,
                "question": q.enunciado,
                "expected_answer": q.respuestaIdeal,
                "actual_aswer": next(item.answerText for item in payload.answerList if item.questionId == q.questionId)
            }            
            answer_list.append(answer)
        
        #a.questionId a.question, a.expected_answer, a.actual_aswer
        answer_feedback_list = attempt_feedback(answer_list)
        
        response = AttemptFeedbacktOut(
                attemptId = created_attempt.User_id, 
                answerList = answer_feedback_list
        )
        
        return response