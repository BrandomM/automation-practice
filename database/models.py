from sqlalchemy import Text, Boolean, Column, Float, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "Users"
    __table_args__ = {"schema": "test"}
    Id = Column(Integer, primary_key=True, index=True)
    Nombre = Column(Text, nullable=False)
    
class Question(Base):
    __tablename__ = "Questions"
    __table_args__ = {"schema": "test"}
    Id = Column(Integer, primary_key=True, index=True)
    Enunciado = Column(Text, nullable=False)
    RespuestaIdeal = Column(Text, nullable=False)

class Attempt(Base):
    __tablename__ = "Attempts"
    __table_args__ = {"schema": "test"}
    Id = Column(Integer, primary_key=True, index=True)
    User_id = Column(Integer, ForeignKey(User.Id))

class Answer(Base):
    __tablename__ = "Answers"
    __table_args__ = {"schema": "test"}
    Id = Column(Integer, primary_key=True, index=True)
    Score = Column(Text)
    Feedback = Column(Text)
    Question_id = Column(Integer, ForeignKey(Question.Id))
    Attempt_id = Column(Integer, ForeignKey(Attempt.Id))
    
    



