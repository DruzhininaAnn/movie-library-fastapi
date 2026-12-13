from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate, UserPasswordUpdate
from app.crud import user as user_crud, genre as genre_crud
from app.core import security

router = APIRouter(prefix="/users", tags=["Пользователи"])


# Получение данных профиля текущего пользователя.
@router.get("/me", response_model=UserResponse)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user


# Частичное изменение профиля (имя, фамилия, любимый жанр).
@router.patch("/me", response_model=UserResponse)
def update_current_user(
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # Проверка того, что обновлённый любимый жанр существует в системе.
    if user_update.favorite_genre_id is not None:
        genre = genre_crud.get_genre(db, genre_id=user_update.favorite_genre_id)
        if not genre:
            raise HTTPException(
                status_code=404, detail="Указанный любимый жанр не найден"
            )

    return user_crud.update_user(db=db, db_user=current_user, user_update=user_update)


# Смена пароля.
@router.put("/password", status_code=status.HTTP_200_OK)
def change_password(
    password_data: UserPasswordUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not security.verify_password(
        password_data.old_password, current_user.hashed_password
    ):
        raise HTTPException(status_code=400, detail="Старый пароль указан неверно")

    new_hashed = security.get_password_hash(password_data.new_password)
    user_crud.update_user_password(
        db=db, db_user=current_user, new_hashed_password=new_hashed
    )
    return {"message": "Пароль успешно изменён"}
