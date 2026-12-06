from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import schemas
from app.database import get_db
from app.service import seats as seat_service


router = APIRouter(prefix="/seats", tags=["seats"])


@router.get("/", response_model=list[schemas.SeatRead])
def get_seats(db: Session = Depends(get_db)):
    return seat_service.get_seats(db)


@router.patch("/status", response_model=list[schemas.SeatSessionResponse])
def update_seats_status(
    seats: schemas.SeatStatusBatch,
    db: Session = Depends(get_db),
):
    return seat_service.update_seats_status(
        db,
        [str(seat_id) for seat_id in seats.seat_ids],
        seats.status,
    )


@router.get("/{seat_id}", response_model=schemas.SeatRead)
def get_seat(seat_id: UUID, db: Session = Depends(get_db)):
    return seat_service.get_seat(db, str(seat_id))


@router.patch("/{seat_id}", response_model=schemas.SeatSessionResponse)
def update_seat(
    seat_id: UUID, seat: schemas.SeatUpdate, db: Session = Depends(get_db)
):
    return seat_service.update_seat(
        db, str(seat_id), seat.dict(exclude_unset=True)
    )