from typing import Optional
from pydantic import BaseModel, EmailStr, Field


# Данные для регистрации нового пользователя.
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    favorite_genre_id: Optional[int] = None


# Данные для редактирования профиля.
class UserUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    favorite_genre_id: Optional[int] = None


# Данные для смены пароля.
class UserPasswordUpdate(BaseModel):
    old_password: str
    new_password: str = Field(..., min_length=6)


# Безопасная карточка пользователя в ответе (т.е. без пароля).
class UserResponse(BaseModel):
    id: int
    email: EmailStr
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    favorite_genre_id: Optional[int] = None

    class Config:
        from_attributes = True
