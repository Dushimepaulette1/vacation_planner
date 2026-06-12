from fastapi import FastAPI
from app.database import create_db_and_tables
from app.routers import auth, users, trips, itineraries

app = FastAPI(title="AI Vacation Planner", version="1.0.0")


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(trips.router)
app.include_router(itineraries.router)


@app.get("/")
def root():
    return {"message": "Welcome to the AI Vacation Planner API"}
