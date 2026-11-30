from fastapi import FastAPI

from app.api.v1 import halls, movies, seats, sessions

app = FastAPI()

app.include_router(halls.router, prefix="/api/v1")
app.include_router(movies.router, prefix="/api/v1")
app.include_router(seats.router, prefix="/api/v1")
app.include_router(sessions.router, prefix="/api/v1")