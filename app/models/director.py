from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base


# Режиссёры (для таблицы).
class Director(Base):
    __tablename__ = "directors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)

    # Связь с фильмами (режиссёр = фильмы этого режиссёра).
    movies = relationship("Movie", back_populates="director")
