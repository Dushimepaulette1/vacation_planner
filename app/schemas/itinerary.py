from typing import Optional, List
from sqlmodel import SQLModel


class DayPlan(SQLModel):
    day: int
    activities: List[str]


class ItineraryCreate(SQLModel):
    trip_id: int
    days: Optional[List[DayPlan]] = None


class ItineraryDayRead(SQLModel):
    day: int
    activities: List[str]


class ItineraryResponse(SQLModel):
    trip_id: int
    itinerary: List[ItineraryDayRead]
    message: str
