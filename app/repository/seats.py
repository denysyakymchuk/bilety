from sqlalchemy.orm import Session

from app.models import Seat


def get_seats(db: Session):
    return db.query(Seat).all()


def get_seat(db: Session, seat_id: str):
    return db.query(Seat).filter(Seat.id == seat_id).first()


def update_seat(db: Session, seat: Seat, data: dict):
    for field, value in data.items():
        setattr(seat, field, value)
    db.commit()
    db.refresh(seat)
    return seat


def update_seats_status(db: Session, seat_ids: list[str], status: bool):
    seats = db.query(Seat).filter(Seat.id.in_(seat_ids)).all()
    found_ids = {seat.id for seat in seats}

    if len(found_ids) != len(set(seat_ids)):
        missing_ids = set(seat_ids) - found_ids
        return None, missing_ids

    for seat in seats:
        seat.status = status

    db.commit()
    for seat in seats:
        db.refresh(seat)
    return seats, set()