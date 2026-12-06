from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models import Hall, Movie
from app.repository import sessions as session_repository


def get_sessions(db: Session):
    return session_repository.get_sessions(db)


def get_session(db: Session, session_id: int):
    session = session_repository.get_session(db, session_id)
    if session is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Session not found")
    return session


def get_session_seats(db: Session, session_id: int):
    get_session(db, session_id)
    return session_repository.get_session_seats(db, session_id)


def _ensure_references_exist(db: Session, data: dict):
    if "movie_id" in data and db.query(Movie.id).filter(Movie.id == data["movie_id"]).first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    if "hall_id" in data and db.query(Hall.id).filter(Hall.id == data["hall_id"]).first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Hall not found")


def create_session(db: Session, data: dict):
    _ensure_references_exist(db, data)
    return session_repository.create_session(db, data)


def update_session(db: Session, session_id: int, data: dict):
    session = get_session(db, session_id)
    _ensure_references_exist(db, data)
    return session_repository.update_session(db, session, data)


def delete_session(db: Session, session_id: int):
    session = get_session(db, session_id)
    session_repository.delete_session(db, session)