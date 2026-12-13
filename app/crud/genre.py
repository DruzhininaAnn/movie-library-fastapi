from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.genre import Genre
from app.schemas.genre import GenreCreate


# Запросы к таблице жанров (поиск, общий список и создание).
def get_genre(db: Session, genre_id: int) -> Optional[Genre]:
    return db.query(Genre).filter(Genre.id == genre_id).first()


def get_genre_by_name(db: Session, name: str) -> Optional[Genre]:
    return db.query(Genre).filter(Genre.name == name).first()


def get_genres(db: Session, skip: int = 0, limit: int = 100) -> List[Genre]:
    return db.query(Genre).offset(skip).limit(limit).all()


def create_genre(db: Session, genre: GenreCreate) -> Genre:
    db_genre = Genre(name=genre.name)
    db.add(db_genre)
    db.commit()
    db.refresh(db_genre)
    return db_genre
