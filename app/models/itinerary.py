from sqlmodel import Field, SQLModel
from typing import Optional


class Itinerary(SQLModel, table=True):
    id: Optional[int] = Field(primary_key=True, default=None)
    trip_id: int = Field(foreign_key="trip.id")
    day: int
    activities: str
