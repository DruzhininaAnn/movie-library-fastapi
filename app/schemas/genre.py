from pydantic import BaseModel, Field


# Схемы для проверки и вывода жанров.
class GenreBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)


class GenreCreate(GenreBase):
    pass


class GenreResponse(GenreBase):
    id: int

    class Config:
        from_attributes = True
