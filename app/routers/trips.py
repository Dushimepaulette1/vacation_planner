from fastapi import APIRouter, Depends, status
from sqlmodel import Session
from app.database import get_db
from app.models.user import User
from app.schemas.trip import TripCreate, TripRead, TripUpdate
from app.auth.jwt import get_current_user
from app.services import trip_service

router = APIRouter(prefix="/trips", tags=["trips"])


@router.post("/", response_model=TripRead, status_code=status.HTTP_201_CREATED)
def create_trip(trip_data: TripCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip = trip_service.create_trip(db, trip_data, current_user)
    return TripRead(**trip.model_dump(), message="Trip created successfully")


@router.get("/", response_model=list[TripRead])
def get_all_trips(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return trip_service.get_all_trips(db, current_user)


@router.get("/{trip_id}", response_model=TripRead)
def get_trip(trip_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return trip_service.get_trip(db, trip_id, current_user)


@router.put("/{trip_id}", response_model=TripRead)
def update_trip(trip_id: int, trip_data: TripUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return trip_service.update_trip(db, trip_id, trip_data, current_user)


@router.delete("/{trip_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_trip(trip_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    trip_service.delete_trip(db, trip_id, current_user)
