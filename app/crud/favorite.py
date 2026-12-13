from typing import List
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.movie import Movie


# Все избранные фильмы пользователя.
def get_user_favorites(user: User) -> List[Movie]:
    return user.favorites


# Добавление фильма в избранное.
def add_favorite(db: Session, user: User, movie: Movie) -> None:
    if movie not in user.favorites:
        user.favorites.append(movie)
        db.commit()


# Удаление фильма из избранного.
def remove_favorite(db: Session, user: User, movie: Movie) -> None:
    if movie in user.favorites:
        user.favorites.remove(movie)
        db.commit()
