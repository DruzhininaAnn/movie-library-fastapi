from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.movie import MovieCreate, MovieUpdate, MovieResponse
from app.crud import movie as movie_crud, genre as genre_crud, director as director_crud

router = APIRouter(prefix="/movies", tags=["Фильмы"])


# Список фильмов (по 12 штук на странице + фильтрация новинок).
@router.get("/", response_model=List[MovieResponse])
def read_movies(
    page: int = Query(
        1, ge=1, description="Номер страницы (по 12 фильмов на странице)"
    ),
    status: Optional[str] = Query(
        None, description="Передайте 'new' для сортировки от новых к старым"
    ),
    db: Session = Depends(get_db),
):
    return movie_crud.get_movies(db=db, page=page, status=status)


# Один фильм по ID.
@router.get("/{movie_id}", response_model=MovieResponse)
def read_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = movie_crud.get_movie(db=db, movie_id=movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    return movie


# Добавление фильма (для авторизованных пользователей).
@router.post("/", response_model=MovieResponse, status_code=status.HTTP_201_CREATED)
def create_movie(
    movie_in: MovieCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not genre_crud.get_genre(db, genre_id=movie_in.genre_id):
        raise HTTPException(status_code=404, detail="Указанный жанр не найден")
    if not director_crud.get_director(db, director_id=movie_in.director_id):
        raise HTTPException(status_code=404, detail="Указанный режиссёр не найден")

    return movie_crud.create_movie(db=db, movie=movie_in)


# Обновление фильма (для авторизованных пользователей).
@router.put("/{movie_id}", response_model=MovieResponse)
def update_movie(
    movie_id: int,
    movie_update: MovieUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    movie = movie_crud.get_movie(db=db, movie_id=movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Фильм не найден")

    if movie_update.genre_id is not None and not genre_crud.get_genre(
        db, movie_update.genre_id
    ):
        raise HTTPException(status_code=404, detail="Указанный жанр не найден")
    if movie_update.director_id is not None and not director_crud.get_director(
        db, movie_update.director_id
    ):
        raise HTTPException(status_code=404, detail="Указанный режиссёр не найден")

    return movie_crud.update_movie(db=db, db_movie=movie, movie_update=movie_update)


# Удаление фильма (для авторизованных пользователей).
@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    movie = movie_crud.get_movie(db=db, movie_id=movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    movie_crud.delete_movie(db=db, db_movie=movie)
    return None
