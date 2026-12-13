from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# Проверка доступности.
def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Добро пожаловать" in response.json()["message"]


def test_full_user_and_movie_flow():
    # Регистрация пользователя.
    user_data = {
        "email": "cho-to_takoe@example.com",
        "password": "strongpassword123",
        "first_name": "Аня",
        "last_name": "Просто",
    }
    reg_res = client.post("/auth/register", json=user_data)
    assert reg_res.status_code in (201, 400)

    # Вход и получение токенов.
    login_res = client.post(
        "/auth/login",
        data={"username": "cho-to_takoe@example.com", "password": "strongpassword123"},
    )
    assert login_res.status_code == 200
    tokens = login_res.json()
    assert "access_token" in tokens
    assert "refresh_token" in tokens

    headers = {"Authorization": f"Bearer {tokens['access_token']}"}

    # Проверка профиля.
    me_res = client.get("/users/me", headers=headers)
    assert me_res.status_code == 200
    assert me_res.json()["email"] == "cho-to_takoe@example.com"

    # Создание жанра и режиссёра.
    genre_res = client.post(
        "/genres/", json={"name": "Фантастика_Тест"}, headers=headers
    )
    genre_id = genre_res.json()["id"] if genre_res.status_code == 201 else 1

    dir_res = client.post("/directors/", json={"name": "Нолан_Тест"}, headers=headers)
    dir_id = dir_res.json()["id"] if dir_res.status_code == 201 else 1

    # Создание фильма и получение списка фильмов.
    movie_data = {
        "title": "А снег идёт...",
        "description": "Фильм про Новый год",
        "year": 2011,
        "rating": 8.8,
        "genre_id": genre_id,
        "director_id": dir_id,
    }
    movie_res = client.post("/movies/", json=movie_data, headers=headers)
    assert movie_res.status_code == 201
    movie_id = movie_res.json()["id"]

    list_res = client.get("/movies/?page=1&status=new")
    assert list_res.status_code == 200
    assert len(list_res.json()) >= 1

    # Добавление и удаление из избранного.
    fav_add = client.post(f"/favorites/{movie_id}", headers=headers)
    assert fav_add.status_code == 200

    fav_del = client.delete(f"/favorites/{movie_id}", headers=headers)
    assert fav_del.status_code == 200
