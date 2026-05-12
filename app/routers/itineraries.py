from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_db
from app.models.itinerary import Itinerary
from app.models.trip import Trip
from app.models.user import User
from app.schemas.itinerary import ItineraryCreate, ItineraryRead
from app.auth.jwt import get_current_user

router = APIRouter(prefix="/itineraries", tags=["itineraries"])


@router.post("/", response_model=list[ItineraryRead])
def create_itinerary(data: ItineraryCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = db.exec(select(Trip).where(Trip.id == data.trip_id, Trip.user_id == current_user.id)).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")

    entries = []
    for day_plan in data.days:
        entry = Itinerary(
            trip_id=data.trip_id,
            day=day_plan.day,
            activities=",".join(day_plan.activities),
        )
        db.add(entry)
        entries.append(entry)

    db.commit()
    for entry in entries:
        db.refresh(entry)

    return entries


@router.get("/{trip_id}", response_model=list[ItineraryRead])
def get_itinerary(trip_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = db.exec(select(Trip).where(Trip.id == trip_id, Trip.user_id == current_user.id)).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")

    return db.exec(select(Itinerary).where(Itinerary.trip_id == trip_id)).all()
