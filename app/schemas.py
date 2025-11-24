# app/schemas.py
from typing import Optional
from pydantic import BaseModel, constr

# Ограниченные строки
KeywordStr = constr(strip_whitespace=True, min_length=1, max_length=100)
DefinitionStr = constr(strip_whitespace=True, min_length=1)

class TermCreate(BaseModel):
    keyword: KeywordStr
    definition: DefinitionStr

    # pydantic v2: конфиг модели (в v1 это было Config + orm_mode)
    model_config = {"extra": "forbid"}

class TermUpdate(BaseModel):
    definition: Optional[DefinitionStr] = None
    model_config = {"extra": "forbid"}

class TermRead(BaseModel):
    id: int
    keyword: str
    definition: str

    # pydantic v2: разрешаем создание модели из атрибутов ORM-объекта
    model_config = {"from_attributes": True}
