from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app import models
from app.api.endpoints import auth, users, movies, genres, directors, favorites

# Таблицы в базе данных.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Онлайн-библиотека фильмов API",
    description="REST API для управления каталогом фильмов, жанров, режиссёров и избранным",
    version="1.0.0",
)

# Настройка CORS.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключение всех 6-ти роутеров к главному приложению.
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(movies.router)
app.include_router(genres.router)
app.include_router(directors.router)
app.include_router(favorites.router)


@app.get("/", tags=["Главная"])
def read_root():
    return {"message": "Добро пожаловать в API онлайн-библиотеки фильмов!"}
