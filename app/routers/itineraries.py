from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.database import get_db
from app.models.user import User
from app.schemas.itinerary import ItineraryCreate, ItineraryResponse
from app.auth.jwt import get_current_user
from app.services import itinerary_service

router = APIRouter(prefix="/itineraries", tags=["itineraries"])


@router.post("/", response_model=ItineraryResponse)
def create_itinerary(data: ItineraryCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Create an itinerary for a trip.

    Provide `days` to save a manual itinerary, or omit it to have an AI
    generate one from the trip's destination, duration, budget, and style.
    """
    return itinerary_service.create_itinerary(db, data, current_user)


@router.get("/{trip_id}", response_model=ItineraryResponse)
def get_itinerary(trip_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return itinerary_service.get_itinerary(db, trip_id, current_user)
