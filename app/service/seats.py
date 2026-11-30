from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models import Hall
from app.repository import seats as seat_repository


def get_seats(db: Session):
    return seat_repository.get_seats(db)


def get_seat(db: Session, seat_id: str):
    seat = seat_repository.get_seat(db, seat_id)
    if seat is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Seat not found")
    return seat


def _ensure_hall_exists(db: Session, hall_id: int):
    if db.query(Hall.id).filter(Hall.id == hall_id).first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Hall not found")


def create_seat(db: Session, data: dict):
    _ensure_hall_exists(db, data["hall_number"])
    return seat_repository.create_seat(db, data)


def update_seat(db: Session, seat_id: str, data: dict):
    seat = get_seat(db, seat_id)
    if "hall_number" in data:
        _ensure_hall_exists(db, data["hall_number"])
    return seat_repository.update_seat(db, seat, data)


def delete_seat(db: Session, seat_id: str):
    seat = get_seat(db, seat_id)
    seat_repository.delete_seat(db, seat)