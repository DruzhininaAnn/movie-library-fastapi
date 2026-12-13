from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.favorite import user_favorites


# Фильмы (для таблицы).
class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    trailer = Column(String, nullable=True)
    year = Column(Integer, nullable=False)
    rating = Column(Float, nullable=True)
    genre_id = Column(Integer, ForeignKey("genres.id"), nullable=False)
    director_id = Column(Integer, ForeignKey("directors.id"), nullable=False)

    # Связи с жанром, режиссёром и избранным у пользователей.
    genre = relationship("Genre", back_populates="movies")
    director = relationship("Director", back_populates="movies")
    favorited_by = relationship(
        "User", secondary=user_favorites, back_populates="favorites"
    )
