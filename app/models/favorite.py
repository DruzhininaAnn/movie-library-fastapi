from sqlalchemy import Column, Integer, ForeignKey, Table
from app.database import Base

# Вспомогательная таблица для избранного.
user_favorites = Table(
    "user_favorites",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("movie_id", Integer, ForeignKey("movies.id"), primary_key=True),
)
