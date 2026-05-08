from sqlmodel import SQLModel, Field
from typing import Optional


class User(SQLModel, table=True):
    id: Optional[int] = Field(primary_key=True, default=None)
    email: str
    username: str
    hashed_password: str
    is_active: bool = True
