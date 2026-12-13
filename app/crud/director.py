from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.director import Director
from app.schemas.director import DirectorCreate


# Запросы к таблице режиссёров (поиск, общий список и создание).
def get_director(db: Session, director_id: int) -> Optional[Director]:
    return db.query(Director).filter(Director.id == director_id).first()


def get_director_by_name(db: Session, name: str) -> Optional[Director]:
    return db.query(Director).filter(Director.name == name).first()


def get_directors(db: Session, skip: int = 0, limit: int = 100) -> List[Director]:
    return db.query(Director).offset(skip).limit(limit).all()


def create_director(db: Session, director: DirectorCreate) -> Director:
    db_director = Director(name=director.name)
    db.add(db_director)
    db.commit()
    db.refresh(db_director)
    return db_director
