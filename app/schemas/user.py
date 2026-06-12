from typing import Optional

from sqlmodel import SQLModel


class UserCreate(SQLModel):
    email: str
    username: str
    password: str


class UserRead(SQLModel):
    id: Optional[int] = None
    email: str
    username: str
    is_active: bool


class UserLogin(SQLModel):
    email: str
    password: str
