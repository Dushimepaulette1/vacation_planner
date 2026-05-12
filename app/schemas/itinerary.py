from typing import Optional, List
from sqlmodel import SQLModel


class DayPlan(SQLModel):
    day: int
    activities: List[str]


class ItineraryCreate(SQLModel):
    trip_id: int
    days: List[DayPlan]


class ItineraryRead(SQLModel):
    id: Optional[int] = None
    trip_id: int
    day: int
    activities: str
