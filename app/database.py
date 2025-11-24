# app/database.py
import os
from pathlib import Path
from sqlmodel import create_engine
from typing import Generator

# по умолчанию относительная sqlite база в ./data/glossary.db
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/glossary.db")

# Если используем файловую sqlite, убедимся, что папка существует
if DATABASE_URL.startswith("sqlite:///") and not DATABASE_URL.startswith("sqlite:///:memory:"):
    # получить путь к файлу из строки вида sqlite:///./data/glossary.db
    db_path_str = DATABASE_URL.replace("sqlite:///", "", 1)
    db_path = Path(db_path_str)
    db_dir = db_path.parent
    if not db_dir.exists():
        db_dir.mkdir(parents=True, exist_ok=True)

# SQLite требует check_same_thread=False
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, echo=False, connect_args=connect_args)


def get_engine():
    return engine


# dependency для FastAPI
def get_session() -> Generator:
    from sqlmodel import Session
    with Session(engine) as session:
        yield session
