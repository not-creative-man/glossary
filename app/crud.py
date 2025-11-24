# app/crud.py
from typing import List, Optional
from sqlalchemy.exc import IntegrityError
from sqlmodel import select, Session
from .models import Term
from .schemas import TermCreate, TermUpdate

def get_terms(session: Session, offset: int = 0, limit: int = 100) -> List[Term]:
    statement = select(Term).offset(offset).limit(limit)
    results = session.exec(statement).all()
    return results

def get_term_by_keyword(session: Session, keyword: str) -> Optional[Term]:
    statement = select(Term).where(Term.keyword == keyword)
    return session.exec(statement).first()

def create_term(session: Session, term_in: TermCreate) -> Term:
    term = Term(keyword=term_in.keyword, definition=term_in.definition)
    session.add(term)
    try:
        session.commit()
        session.refresh(term)
        return term
    except IntegrityError:
        session.rollback()
        raise

def update_term_by_keyword(session: Session, keyword: str, term_in: TermUpdate) -> Optional[Term]:
    term = get_term_by_keyword(session, keyword)
    if not term:
        return None
    if term_in.definition is not None:
        term.definition = term_in.definition
    session.add(term)
    session.commit()
    session.refresh(term)
    return term

def delete_term_by_keyword(session: Session, keyword: str) -> bool:
    term = get_term_by_keyword(session, keyword)
    if not term:
        return False
    session.delete(term)
    session.commit()
    return True
