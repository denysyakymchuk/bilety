from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app import schemas
from app.database import get_db
from app.service import seats as seat_service


router = APIRouter(prefix="/seats", tags=["seats"])


@router.get("/", response_model=list[schemas.SeatRead])
def get_seats(db: Session = Depends(get_db)):
    return seat_service.get_seats(db)


@router.post("/", response_model=schemas.SeatRead, status_code=status.HTTP_201_CREATED)
def create_seat(seat: schemas.SeatCreate, db: Session = Depends(get_db)):
    return seat_service.create_seat(db, seat.dict(exclude_unset=True))


@router.get("/{seat_id}", response_model=schemas.SeatRead)
def get_seat(seat_id: UUID, db: Session = Depends(get_db)):
    return seat_service.get_seat(db, str(seat_id))


@router.patch("/{seat_id}", response_model=schemas.SeatRead)
def update_seat(
    seat_id: UUID, seat: schemas.SeatUpdate, db: Session = Depends(get_db)
):
    return seat_service.update_seat(
        db, str(seat_id), seat.dict(exclude_unset=True)
    )


@router.delete("/{seat_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_seat(seat_id: UUID, db: Session = Depends(get_db)):
    seat_service.delete_seat(db, str(seat_id))
    return Response(status_code=status.HTTP_204_NO_CONTENT)