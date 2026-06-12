from fastapi import APIRouter, Depends, BackgroundTasks
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session
from app.database import get_db
from app.schemas.user import UserCreate, UserRead
from app.auth.jwt import create_access_token
from app.services.user_service import create_user, authenticate_user

router = APIRouter(prefix="/auth", tags=["auth"])


def send_welcome_email(email: str, username: str):
    print(f"Welcome email sent to {email} for user {username}")


@router.post("/register", response_model=UserRead, status_code=201)
def register(user_data: UserCreate, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    user = create_user(db, user_data)
    background_tasks.add_task(send_welcome_email, user.email, user.username)
    return user


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    token = create_access_token({"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}
