from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.genre import GenreCreate, GenreResponse
from app.crud import genre as genre_crud

router = APIRouter(prefix="/genres", tags=["Жанры"])


# Список всех жанров.
@router.get("/", response_model=List[GenreResponse])
def read_genres(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return genre_crud.get_genres(db=db, skip=skip, limit=limit)


# Один жанр по ID.
@router.get("/{genre_id}", response_model=GenreResponse)
def read_genre(genre_id: int, db: Session = Depends(get_db)):
    genre = genre_crud.get_genre(db=db, genre_id=genre_id)
    if not genre:
        raise HTTPException(status_code=404, detail="Жанр не найден")
    return genre


# Добавление нового жанра (только для авторизованных пользователей).
@router.post("/", response_model=GenreResponse, status_code=status.HTTP_201_CREATED)
def create_genre(
    genre_in: GenreCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    existing = genre_crud.get_genre_by_name(db=db, name=genre_in.name)
    if existing:
        raise HTTPException(status_code=400, detail="Такой жанр уже существует")
    return genre_crud.create_genre(db=db, genre=genre_in)
