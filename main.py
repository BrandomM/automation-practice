# main.py
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api import question_route, attempt_route, chat_analysis_route

def main():
    return

app = FastAPI(
    title="Automation practice",
    description="BackEnd de la automatizacion con IA",
    version="1.0.0"
)


app.include_router(question_route.router)
app.include_router(attempt_route.router)
app.include_router(chat_analysis_route.router)

origins = [
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
