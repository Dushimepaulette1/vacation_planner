from sqlmodel import Session, select
from fastapi import HTTPException
from app.models.trip import Trip
from app.models.user import User
from app.schemas.trip import TripCreate, TripUpdate


def create_trip(db: Session, trip_data: TripCreate, current_user: User) -> Trip:
    trip = Trip(**trip_data.model_dump(), user_id=current_user.id)
    db.add(trip)
    db.commit()
    db.refresh(trip)
    return trip


def get_all_trips(db: Session, current_user: User) -> list[Trip]:
    return db.exec(select(Trip).where(Trip.user_id == current_user.id)).all()


def get_trip(db: Session, trip_id: int, current_user: User) -> Trip:
    trip = db.exec(select(Trip).where(Trip.id == trip_id, Trip.user_id == current_user.id)).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    return trip


def update_trip(db: Session, trip_id: int, trip_data: TripUpdate, current_user: User) -> Trip:
    trip = get_trip(db, trip_id, current_user)

    for key, value in trip_data.model_dump(exclude_unset=True).items():
        setattr(trip, key, value)

    db.add(trip)
    db.commit()
    db.refresh(trip)
    return trip


def delete_trip(db: Session, trip_id: int, current_user: User) -> None:
    trip = get_trip(db, trip_id, current_user)
    db.delete(trip)
    db.commit()
