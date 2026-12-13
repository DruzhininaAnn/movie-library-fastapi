from typing import Optional
from pydantic import BaseModel, Field


# Базовые поля фильма ("анкета" фильма).
class MovieBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    trailer: Optional[str] = None
    year: int = Field(..., ge=1888, le=2030)
    rating: Optional[float] = Field(None, ge=0.0, le=10.0)
    genre_id: int
    director_id: int


# Схема для добавления нового фильма.
class MovieCreate(MovieBase):
    pass


# Схема для обновления фильма (частичного).
class MovieUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    trailer: Optional[str] = None
    year: Optional[int] = Field(None, ge=1888, le=2030)
    rating: Optional[float] = Field(None, ge=0.0, le=10.0)
    genre_id: Optional[int] = None
    director_id: Optional[int] = None


# Ответ сервеса (присвоение фильму ID).
class MovieResponse(MovieBase):
    id: int

    class Config:
        from_attributes = True
