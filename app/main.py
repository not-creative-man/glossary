# app/main.py
from fastapi import FastAPI, Depends, HTTPException, status
from typing import List
from sqlmodel import SQLModel
from sqlalchemy.exc import IntegrityError, OperationalError

from .database import get_engine, get_session
from .crud import get_terms, get_term_by_keyword, create_term, update_term_by_keyword, delete_term_by_keyword
from .schemas import TermCreate, TermRead, TermUpdate
from .models import Term

app = FastAPI(
    title="Glossary API",
    description="REST API for a small glossary (FastAPI + SQLModel + SQLite). Swagger UI available at /docs.",
    version="1.0.0"
)


@app.on_event("startup")
def on_startup():
    """
    Автоматическое создание таблиц (простая миграция).
    При старте приложение создаст таблицы, если их ещё нет.
    """
    engine = get_engine()
    try:
        SQLModel.metadata.create_all(engine)
    except OperationalError as e:
        # если не можем открыть БД — пробрасываем исключение, чтобы видеть причину в логах
        raise RuntimeError(f"Can't create/connect DB: {e}") from e


@app.get("/terms", response_model=List[TermRead])
def api_get_terms(offset: int = 0, limit: int = 100, session=Depends(get_session)):
    terms = get_terms(session, offset=offset, limit=limit)
    return terms


@app.get("/terms/{keyword}", response_model=TermRead)
def api_get_term(keyword: str, session=Depends(get_session)):
    term = get_term_by_keyword(session, keyword)
    if not term:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Term not found")
    return term


@app.post("/terms", response_model=TermRead, status_code=status.HTTP_201_CREATED)
def api_create_term(payload: TermCreate, session=Depends(get_session)):
    try:
        term = create_term(session, payload)
        return term
    except IntegrityError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Term with this keyword already exists")


@app.put("/terms/{keyword}", response_model=TermRead)
def api_update_term(keyword: str, payload: TermUpdate, session=Depends(get_session)):
    updated = update_term_by_keyword(session, keyword, payload)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Term not found")
    return updated


@app.delete("/terms/{keyword}", status_code=status.HTTP_204_NO_CONTENT)
def api_delete_term(keyword: str, session=Depends(get_session)):
    ok = delete_term_by_keyword(session, keyword)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Term not found")
    return
