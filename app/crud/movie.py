from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.movie import Movie
from app.schemas.movie import MovieCreate, MovieUpdate


# Поиск фильма по ID.
def get_movie(db: Session, movie_id: int) -> Optional[Movie]:
    return db.query(Movie).filter(Movie.id == movie_id).first()


# Список фильмов (по 12 на страницу) и сортировка новинок.
def get_movies(
    db: Session, page: int = 1, status: Optional[str] = None, limit: int = 12
) -> List[Movie]:
    query = db.query(Movie)

    # Сортировка от самых новых фильмов к старым (по запросу).
    if status == "new":
        query = query.order_by(Movie.year.desc(), Movie.id.desc())

    # Определение "местоположения" пользователя (сколько страниц "позади" нужно скрыть).
    skip = (page - 1) * limit
    return query.offset(skip).limit(limit).all()


# Создание нового фильма.
def create_movie(db: Session, movie: MovieCreate) -> Movie:
    db_movie = Movie(**movie.model_dump())
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie


# Обновление данных фильма.
def update_movie(db: Session, db_movie: Movie, movie_update: MovieUpdate) -> Movie:
    update_data = movie_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_movie, key, value)
    db.commit()
    db.refresh(db_movie)
    return db_movie


# Удаление фильма.
def delete_movie(db: Session, db_movie: Movie) -> None:
    db.delete(db_movie)
    db.commit()
