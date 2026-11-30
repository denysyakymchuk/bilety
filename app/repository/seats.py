from sqlalchemy.orm import Session

from app.models import Seat


def get_seats(db: Session):
    return db.query(Seat).all()


def get_seat(db: Session, seat_id: str):
    return db.query(Seat).filter(Seat.id == seat_id).first()


def create_seat(db: Session, data: dict):
    seat = Seat(**data)
    db.add(seat)
    db.commit()
    db.refresh(seat)
    return seat


def update_seat(db: Session, seat: Seat, data: dict):
    for field, value in data.items():
        setattr(seat, field, value)
    db.commit()
    db.refresh(seat)
    return seat


def delete_seat(db: Session, seat: Seat):
    db.delete(seat)
    db.commit()