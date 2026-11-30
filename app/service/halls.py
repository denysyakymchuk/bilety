from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repository import halls as hall_repository


def get_halls(db: Session):
    return hall_repository.get_halls(db)


def get_hall(db: Session, hall_id: int):
    hall = hall_repository.get_hall(db, hall_id)
    if hall is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Hall not found")
    return hall


def create_hall(db: Session, data: dict):
    return hall_repository.create_hall(db, data)


def update_hall(db: Session, hall_id: int, data: dict):
    hall = get_hall(db, hall_id)
    return hall_repository.update_hall(db, hall, data)


def delete_hall(db: Session, hall_id: int):
    hall = get_hall(db, hall_id)
    hall_repository.delete_hall(db, hall)