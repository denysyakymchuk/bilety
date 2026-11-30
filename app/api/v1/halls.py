from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app import schemas
from app.database import get_db
from app.service import halls as hall_service


router = APIRouter(prefix="/halls", tags=["halls"])


@router.get("/", response_model=list[schemas.HallRead])
def get_halls(db: Session = Depends(get_db)):
    return hall_service.get_halls(db)


@router.post("/", response_model=schemas.HallRead, status_code=status.HTTP_201_CREATED)
def create_hall(hall: schemas.HallCreate, db: Session = Depends(get_db)):
    return hall_service.create_hall(db, hall.dict(exclude_unset=True))


@router.get("/{hall_id}", response_model=schemas.HallRead)
def get_hall(hall_id: int, db: Session = Depends(get_db)):
    return hall_service.get_hall(db, hall_id)


@router.patch("/{hall_id}", response_model=schemas.HallRead)
def update_hall(
    hall_id: int, hall: schemas.HallUpdate, db: Session = Depends(get_db)
):
    return hall_service.update_hall(
        db, hall_id, hall.dict(exclude_unset=True)
    )


@router.delete("/{hall_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_hall(hall_id: int, db: Session = Depends(get_db)):
    hall_service.delete_hall(db, hall_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)