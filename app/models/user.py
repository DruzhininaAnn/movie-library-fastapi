from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.favorite import user_favorites


# Пользователи (для таблицы).
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    first_name = Column(String, nullable=True)
    last_name = Column(String, nullable=True)
    favorite_genre_id = Column(Integer, ForeignKey("genres.id"), nullable=True)

    # Связи с любимым жанром и избранными фильмами.
    favorite_genre = relationship("Genre")
    favorites = relationship(
        "Movie", secondary=user_favorites, back_populates="favorited_by"
    )
