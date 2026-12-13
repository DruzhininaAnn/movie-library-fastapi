from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.user import UserCreate, UserResponse
from app.schemas.token import Token, TokenRefresh
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["Авторизация"])


# Регистрация нового пользователя.
@router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    return auth_service.register_user(db=db, user_in=user_in)


# Вход и получение двух токенов.
@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)
):
    return auth_service.authenticate_user(
        db=db, email=form_data.username, password=form_data.password
    )


# Обновление пары токенов по refresh-токену.
@router.put("/refresh", response_model=Token)
def refresh_token(token_data: TokenRefresh, db: Session = Depends(get_db)):
    return auth_service.refresh_tokens(db=db, refresh_token=token_data.refresh_token)
