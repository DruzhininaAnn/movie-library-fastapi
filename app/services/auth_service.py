from fastapi import HTTPException, status
from sqlalchemy.orm import Session
import jwt

from app.core.config import settings
from app.core import security
from app.crud import user as user_crud
from app.schemas.user import UserCreate
from app.schemas.token import Token


# Регистрация нового пользователя (с проверкой уникальности по email).
def register_user(db: Session, user_in: UserCreate):
    existing_user = user_crud.get_user_by_email(db, email=user_in.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Пользователь с таким email уже зарегистрирован",
        )
    hashed_password = security.get_password_hash(user_in.password)
    return user_crud.create_user(db, user=user_in, hashed_password=hashed_password)


# Проверка логина (email) и пароля + выдача токенов.
def authenticate_user(db: Session, email: str, password: str) -> Token:
    user = user_crud.get_user_by_email(db, email=email)
    if not user or not security.verify_password(password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный email или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = security.create_access_token(data={"sub": user.email})
    refresh_token = security.create_refresh_token(data={"sub": user.email})
    return Token(
        access_token=access_token, refresh_token=refresh_token, token_type="bearer"
    )


# Обновление пары токенов по действующему refresh-токену.
def refresh_tokens(db: Session, refresh_token: str) -> Token:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Недействительный или просроченный refresh_token",
    )
    try:
        payload = jwt.decode(
            refresh_token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        email: str = payload.get("sub")
        token_type: str = payload.get("type")
        # Проверка, что передали именно refresh-токен, а не обычный access-токен.
        if email is None or token_type != "refresh":
            raise credentials_exception
    except jwt.PyJWTError:
        raise credentials_exception

    user = user_crud.get_user_by_email(db, email=email)
    if not user:
        raise credentials_exception

    new_access = security.create_access_token(data={"sub": user.email})
    new_refresh = security.create_refresh_token(data={"sub": user.email})
    return Token(
        access_token=new_access, refresh_token=new_refresh, token_type="bearer"
    )
