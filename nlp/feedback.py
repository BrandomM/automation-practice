from openai import OpenAI
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import json

load_dotenv()

API_KEY=os.getenv("API_KEY")
client = OpenAI(api_key=API_KEY)

class QuestionAnalysis(BaseModel):
    score: int
    feedback: str

developer_prompt = """
Eres un evaluador experto encargado de calificar respuestas abiertas.
Debes analizar la respuesta del usuario comparándola con la respuesta ideal (los elementos que deben incluir) y generar:

1. Un puntaje entre 0 y 100.
2. Un feedback personalizado.

Debes devolver EXCLUSIVAMENTE un JSON válido con esta estructura:

{
  "score": VALOR_ENTERO,
  "feedback": "TEXTO"
}

No incluyas nada afuera del JSON.
"""

def single_answer_feedback(user_input):
    response = client.responses.parse(
    model="gpt-5-nano",
    input=[
        {
            "role": "developer",
            "content": developer_prompt
        },
        {
            "role": "user",
            "content": str(user_input)
        }
    ],
    text_format=QuestionAnalysis)
    
    feedback = json.loads(response.output_text)
    
    return feedback
    

def attempt_feedback(answer_list):
    a_feedback = list()
    for a in answer_list:
        user_input = {
        "pregunta": a["question"],
        "respuesta_ideal": a["expected_answer"],
        "respuesta_obtenida": a["actual_aswer"]
        }
        feedback = single_answer_feedback(user_input)
        a_feedback.append({"questionId": a["questionId"], "score": feedback["score"], "feedback": feedback["feedback"]})
        
    return a_feedback
        