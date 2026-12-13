from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# Движок для сессий.
engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})


# Каждая новая сессия.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Класс (для таблиц).
Base = declarative_base()


# Открытие доступа к базе для запроса и закрытие.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
