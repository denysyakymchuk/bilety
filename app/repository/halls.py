from sqlalchemy.orm import Session

from app.models import Hall


def get_halls(db: Session):
    return db.query(Hall).all()


def get_hall(db: Session, hall_id: int):
    return db.query(Hall).filter(Hall.id == hall_id).first()


def create_hall(db: Session, data: dict):
    hall = Hall(**data)
    db.add(hall)
    db.commit()
    db.refresh(hall)
    return hall


def update_hall(db: Session, hall: Hall, data: dict):
    for field, value in data.items():
        setattr(hall, field, value)
    db.commit()
    db.refresh(hall)
    return hall


def delete_hall(db: Session, hall: Hall):
    db.delete(hall)
    db.commit()