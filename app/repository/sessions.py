from sqlalchemy.orm import Session

from app.models import Hall, MovieSession, Seat


def get_sessions(db: Session):
    return db.query(MovieSession).all()


def get_session(db: Session, session_id: int):
    return db.query(MovieSession).filter(MovieSession.id == session_id).first()


def get_session_seats(db: Session, session_id: int):
    return (
        db.query(Seat)
        .filter(Seat.movie_session_id == session_id)
        .order_by(Seat.seat_number)
        .all()
    )


def _create_session_seats(db: Session, session: MovieSession, hall: Hall):
    seats_amount = hall.seats_amount or 0
    db.add_all(
        [
            Seat(
                seat_number=seat_number,
                hall_number=session.hall_id,
                movie_session_id=session.id,
                status=False,
            )
            for seat_number in range(1, seats_amount + 1)
        ]
    )


def create_session(db: Session, data: dict):
    session = MovieSession(**data)
    db.add(session)
    db.flush()

    hall = db.query(Hall).filter(Hall.id == data["hall_id"]).first()
    _create_session_seats(db, session, hall)

    db.commit()
    db.refresh(session)
    return session


def update_session(db: Session, session: MovieSession, data: dict):
    hall_changed = "hall_id" in data and data["hall_id"] != session.hall_id

    for field, value in data.items():
        setattr(session, field, value)

    if hall_changed:
        db.flush()
        db.query(Seat).filter(Seat.movie_session_id == session.id).delete(
            synchronize_session=False
        )
        hall = db.query(Hall).filter(Hall.id == session.hall_id).first()
        _create_session_seats(db, session, hall)

    db.commit()
    db.refresh(session)
    return session


def delete_session(db: Session, session: MovieSession):
    db.query(Seat).filter(Seat.movie_session_id == session.id).delete(
        synchronize_session=False
    )
    db.delete(session)
    db.commit()