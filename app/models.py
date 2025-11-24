# app/models.py
from typing import Optional
from sqlmodel import SQLModel, Field
from sqlalchemy import Column, String, Text

class Term(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    # уникальный ключ (keyword), ограничение длины и индекс
    keyword: str = Field(
        sa_column=Column(String(100), unique=True, index=True, nullable=False)
    )

    # определение (definition)
    definition: str = Field(
        sa_column=Column(Text, nullable=False)
    )
