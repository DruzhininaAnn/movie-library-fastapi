from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.movie import MovieResponse
from app.crud import movie as movie_crud, favorite as favorite_crud

router = APIRouter(prefix="/favorites", tags=["Избранное"])


# Избранные фильмы пользователя.
@router.get("/", response_model=List[MovieResponse])
def read_favorites(current_user: User = Depends(get_current_user)):
    return favorite_crud.get_user_favorites(user=current_user)


# Добавление фильма в избранное.
@router.post("/{movie_id}", status_code=status.HTTP_200_OK)
def add_favorite(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    movie = movie_crud.get_movie(db=db, movie_id=movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    if movie in current_user.favorites:
        raise HTTPException(status_code=400, detail="Фильм уже находится в избранном")

    favorite_crud.add_favorite(db=db, user=current_user, movie=movie)
    return {"message": "Фильм добавлен в избранное"}


# Удаление фильма из избранного.
@router.delete("/{movie_id}", status_code=status.HTTP_200_OK)
def remove_favorite(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    movie = movie_crud.get_movie(db=db, movie_id=movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    if movie not in current_user.favorites:
        raise HTTPException(status_code=400, detail="Фильма нет в избранном")

    favorite_crud.remove_favorite(db=db, user=current_user, movie=movie)
    return {"message": "Фильм удалён из избранного"}
