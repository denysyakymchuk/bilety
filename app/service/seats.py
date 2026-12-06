from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repository import seats as seat_repository


def get_seats(db: Session):
    return seat_repository.get_seats(db)


def get_seat(db: Session, seat_id: str):
    seat = seat_repository.get_seat(db, seat_id)
    if seat is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Seat not found")
    return seat


def update_seat(db: Session, seat_id: str, data: dict):
    seat = get_seat(db, seat_id)
    seat_repository.update_seat(db, seat, data)
    db.refresh(seat.movie_session)
    return {
        "seat": seat,
        "session": seat.movie_session,
    }


def update_seats_status(db: Session, seat_ids: list[str], status_value: bool):
    if not seat_ids:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="seat_ids must not be empty",
        )

    seats, missing_ids = seat_repository.update_seats_status(
        db,
        seat_ids,
        status_value,
    )
    if missing_ids:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Some seats were not found",
                "seat_ids": sorted(missing_ids),
            },
        )
    return [
        {
            "seat": seat,
            "session": seat.movie_session,
        }
        for seat in seats
    ]
