from pydantic import BaseModel, Field


# Схемы для проверки и вывода режиссёров.
class DirectorBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)


class DirectorCreate(DirectorBase):
    pass


class DirectorResponse(DirectorBase):
    id: int

    class Config:
        from_attributes = True
