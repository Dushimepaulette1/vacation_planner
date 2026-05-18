from sqlmodel import Session, select
from fastapi import HTTPException
from app.models.itinerary import Itinerary
from app.models.trip import Trip
from app.models.user import User
from app.schemas.itinerary import ItineraryCreate, ItineraryDayRead, ItineraryResponse


def create_itinerary(db: Session, data: ItineraryCreate, current_user: User) -> ItineraryResponse:
    trip = db.exec(select(Trip).where(Trip.id == data.trip_id, Trip.user_id == current_user.id)).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")

    for day_plan in data.days:
        entry = Itinerary(
            trip_id=data.trip_id,
            day=day_plan.day,
            activities=",".join(day_plan.activities),
        )
        db.add(entry)

    db.commit()

    return ItineraryResponse(
        trip_id=data.trip_id,
        itinerary=[ItineraryDayRead(day=d.day, activities=d.activities) for d in data.days],
        message="Itinerary created successfully",
    )


def get_itinerary(db: Session, trip_id: int, current_user: User) -> ItineraryResponse:
    trip = db.exec(select(Trip).where(Trip.id == trip_id, Trip.user_id == current_user.id)).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")

    entries = db.exec(select(Itinerary).where(Itinerary.trip_id == trip_id)).all()
    days = [ItineraryDayRead(day=e.day, activities=e.activities.split(",")) for e in entries]

    return ItineraryResponse(
        trip_id=trip_id,
        itinerary=days,
        message="Itinerary retrieved successfully",
    )
