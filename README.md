# AI Vacation Planner

A FastAPI backend for planning vacations — users can register, create trips, and store itineraries.

## Architecture

```
vacation_planner/
├── app/
│   ├── main.py          # FastAPI app entry point
│   ├── config.py        # Environment variable settings
│   ├── database.py      # Database engine and session
│   ├── models/          # SQLModel table definitions (User, Trip, Itinerary)
│   ├── schemas/         # Pydantic schemas for request/response validation
│   ├── routers/         # API route handlers (auth, users, trips, itineraries)
│   └── auth/            # JWT token logic
├── .env                 # Environment variables (not committed)
└── requirements.txt     # Python dependencies
```

**Stack:** FastAPI, SQLModel, SQLite, JWT (python-jose), bcrypt (passlib)

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/Dushimepaulette1/vacation_planner.git
   cd vacation_planner
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # Windows Git Bash
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file:
   ```
   DATABASE_URL=sqlite:///./vacation_planner.db
   SECRET_KEY=your-secret-key-here
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```
   Generate a secret key with:
   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

5. Run the server:
   ```bash
   uvicorn app.main:app --reload
   ```

6. Open the API docs: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description | Auth required |
|--------|----------|-------------|---------------|
| POST | /auth/register | Register a new user | No |
| POST | /auth/login | Login and get token | No |
| GET | /users/me | Get current user profile | Yes |
| POST | /trips/ | Create a trip | Yes |
| GET | /trips/ | Get all your trips | Yes |
| GET | /trips/{id} | Get a single trip | Yes |
| PUT | /trips/{id} | Update a trip | Yes |
| DELETE | /trips/{id} | Delete a trip | Yes |
| POST | /itineraries/ | Create an itinerary | Yes |
| GET | /itineraries/{trip_id} | Get itinerary for a trip | Yes |
