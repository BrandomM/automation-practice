from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional

class QuestionOut(BaseModel):
    questionId: Optional[int]
    enunciado: Optional[str] 
    
    class Config:
        from_attributes = True
        
class QuestionOutModel(BaseModel):
    questionId: Optional[int]
    enunciado: Optional[str] 
    respuestaIdeal: Optional[str]
    
    class Config:
        from_attributes = True

class AnswerIn(BaseModel):
    questionId: Optional[int]
    answerText: Optional[str]
    
    class Config:
        from_attributes = True

class AnswerCreateIn(BaseModel):
    attemptId: Optional[int]
    questionId: Optional[int]
    score: Optional[int]
    feedback: Optional[str]
    
    class Config:
        from_attributes = True

class AttemptIn(BaseModel):
    userId: Optional[int]
    answerList: List[AnswerIn]
    
    class Config:
        from_attributes = True

class AttemptCreateOut(BaseModel):
    attemptId: Optional[int]
    userId: Optional[int]

class AnswerFeedbackOut(BaseModel):
    questionId: Optional[int]
    score: Optional[int]
    feedback: Optional[str]
    
    class Config:
        from_attributes = True

class AttemptFeedbacktOut(BaseModel):
    attemptId: Optional[int]
    answerList: List[AnswerFeedbackOut]
    
    class Config:
        from_attributes = True

class ChatAnalysisIn(BaseModel):
    chat_text: str

class ChatAnalysisOut(BaseModel):
    errores: list[str]
    necesidades: list[str]
    acciones: list[str]
    feedback: str