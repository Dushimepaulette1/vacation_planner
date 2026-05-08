from sqlmodel import SQLModel, Field
from typing import Optional


class Trip(SQLModel, table=True):
    id: Optional[int] = Field(primary_key=True, default=None)
    destination: str
    days: int
    budget: float
    trip_style: str
    user_id: int = Field(foreign_key="user.id")
