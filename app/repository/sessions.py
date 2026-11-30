from sqlalchemy.orm import Session

from app.models import MovieSession


def get_sessions(db: Session):
    return db.query(MovieSession).all()


def get_session(db: Session, session_id: int):
    return db.query(MovieSession).filter(MovieSession.id == session_id).first()


def create_session(db: Session, data: dict):
    session = MovieSession(**data)
    db.add(session)
    db.commit()
    db.refresh(session)
    return session


def update_session(db: Session, session: MovieSession, data: dict):
    for field, value in data.items():
        setattr(session, field, value)
    db.commit()
    db.refresh(session)
    return session


def delete_session(db: Session, session: MovieSession):
    db.delete(session)
    db.commit()