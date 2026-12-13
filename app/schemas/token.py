from pydantic import BaseModel


# Схемы для выдачи и обновления токенов (пропуска к сессии).
class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenRefresh(BaseModel):
    refresh_token: str
