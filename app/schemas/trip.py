from typing import Optional
from sqlmodel import SQLModel


class TripCreate(SQLModel):
    destination: str
    days: int
    budget: float
    trip_style: str


class TripRead(SQLModel):
    id: Optional[int] = None
    destination: str
    days: int
    budget: float
    trip_style: str
    user_id: int
    message: Optional[str] = None


class TripUpdate(SQLModel):
    destination: Optional[str] = None
    days: Optional[int] = None
    budget: Optional[float] = None
    trip_style: Optional[str] = None
