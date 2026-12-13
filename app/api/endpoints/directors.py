from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.director import DirectorCreate, DirectorResponse
from app.crud import director as director_crud

router = APIRouter(prefix="/directors", tags=["Режиссёры"])


# Список всех режиссёров.
@router.get("/", response_model=List[DirectorResponse])
def read_directors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return director_crud.get_directors(db=db, skip=skip, limit=limit)


# Один режиссёр по ID.
@router.get("/{director_id}", response_model=DirectorResponse)
def read_director(director_id: int, db: Session = Depends(get_db)):
    director = director_crud.get_director(db=db, director_id=director_id)
    if not director:
        raise HTTPException(status_code=404, detail="Режиссёр не найден")
    return director


# Добавление нового режиссёра (только для авторизованных).
@router.post("/", response_model=DirectorResponse, status_code=status.HTTP_201_CREATED)
def create_director(
    director_in: DirectorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    existing = director_crud.get_director_by_name(db=db, name=director_in.name)
    if existing:
        raise HTTPException(status_code=400, detail="Такой режиссёр уже существует")
    return director_crud.create_director(db=db, director=director_in)
