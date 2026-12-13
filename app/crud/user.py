from typing import Optional
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


# Поиск пользователя по ID.
def get_user(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()


# Поиск пользователя по email (для входа и проверки уникальности).
def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()


# Создание нового пользователя.
def create_user(db: Session, user: UserCreate, hashed_password: str) -> User:
    db_user = User(
        email=user.email,
        hashed_password=hashed_password,
        first_name=user.first_name,
        last_name=user.last_name,
        favorite_genre_id=user.favorite_genre_id,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


# Обновление данных профиля пользователя.
def update_user(db: Session, db_user: User, user_update: UserUpdate) -> User:
    update_data = user_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_user, key, value)
    db.commit()
    db.refresh(db_user)
    return db_user


# Обновление пароля пользователя.
def update_user_password(db: Session, db_user: User, new_hashed_password: str) -> User:
    db_user.hashed_password = new_hashed_password
    db.commit()
    db.refresh(db_user)
    return db_user
