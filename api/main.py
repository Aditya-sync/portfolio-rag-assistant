import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from fastapi import FastAPI
from pydantic import BaseModel
from src.rag_chain import answer_question

app = FastAPI(title="Portfolio RAG Assistant")


class Query(BaseModel):
    question: str


class Answer(BaseModel):
    answer: str
    sources: list[str]


@app.get("/")
def root():
    return {"status": "Portfolio RAG Assistant is running"}


@app.post("/ask", response_model=Answer)
def ask(query: Query):
    result = answer_question(query.question)
    return Answer(answer=result["answer"], sources=result["sources"])