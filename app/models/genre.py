from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base


# Жанры (для таблицы).
class Genre(Base):
    __tablename__ = "genres"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)

    # Связь с фильмами (жанр = фильмы этого жанра).
    movies = relationship("Movie", back_populates="genre")
