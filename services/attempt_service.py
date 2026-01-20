from typing import List, Optional
from sqlalchemy.orm import Session
from database.attempt_repository import AttemptRepository
from database import models

from api.schemas import AttemptIn, AttemptFeedbacktOut, AnswerCreateIn
from nlp.feedback import attempt_feedback
from services.question_service import QuestionService
from services.answer_service import AnswerService

class AttemptService:
    def __init__(self, session: Session):
        self.repo = AttemptRepository(session)
        self.questionService = QuestionService(session)
        self.answerService = AnswerService(session)
    
    def create_attempt(self,payload:AttemptIn):
        
        #Crear el nuevo intento
        new_attempt =models.Attempt(
            User_id=payload.userId
        )
        
        created_attempt =self.repo.create_attempt(new_attempt)
        
        #Consultar la lista de preguntas
        question_list = self.questionService.list_questions_model()
        
        #Preparar el objeto que consume el modelo de IA
        answer_list = []
        for q in question_list:
            answer = {
                "questionId": q.questionId,
                "question": q.enunciado,
                "expected_answer": q.respuestaIdeal,
                "actual_aswer": next(item.answerText for item in payload.answerList if item.questionId == q.questionId)
            }            
            answer_list.append(answer)
        
        #Llamar el modelo de IA
        answer_feedback_list = attempt_feedback(answer_list)
        
        #Preparar la respuesta de la API
        response = AttemptFeedbacktOut(
                attemptId = created_attempt.Id, 
                answerList = answer_feedback_list
        )
        
        #Insertar respuestas en la BD
        for answer in answer_feedback_list:
            new_answer = AnswerCreateIn(
                attemptId= created_attempt.Id,
                questionId= answer["questionId"],
                score= answer["score"],
                feedback= answer["feedback"]
            )
            _ = self.answerService.create_answer(new_answer)
        
        return response