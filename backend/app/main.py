from fastapi import FastAPI
from pydantic import BaseModel

from app.rag.retriever import retrieve
from app.llm.prompts import build_prompt
from app.llm.gemini_client import ask_gemini

app = FastAPI()


class QueryRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {"message": "PSX RAG API Running"}


@app.post("/chat")
def chat(request: QueryRequest):

    query = request.question

    results = retrieve(query)

    contexts = results["documents"][0]

    prompt = build_prompt(query, contexts)

    answer = ask_gemini(prompt)

    return {
        "question": query,
        "answer": answer
    }