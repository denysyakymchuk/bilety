from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app import schemas
from app.database import get_db
from app.service import sessions as session_service


router = APIRouter(prefix="/sessions", tags=["sessions"])


@router.get("/", response_model=list[schemas.MovieSessionRead])
def get_sessions(db: Session = Depends(get_db)):
    return session_service.get_sessions(db)


@router.post(
    "/", response_model=schemas.MovieSessionRead, status_code=status.HTTP_201_CREATED
)
def create_session(
    session: schemas.MovieSessionCreate, db: Session = Depends(get_db)
):
    return session_service.create_session(db, session.dict(exclude_unset=True))


@router.get("/{session_id}", response_model=schemas.MovieSessionRead)
def get_session(session_id: int, db: Session = Depends(get_db)):
    return session_service.get_session(db, session_id)


@router.get("/{session_id}/seats", response_model=list[schemas.SeatRead])
def get_session_seats(session_id: int, db: Session = Depends(get_db)):
    return session_service.get_session_seats(db, session_id)


@router.patch("/{session_id}", response_model=schemas.MovieSessionRead)
def update_session(
    session_id: int,
    session: schemas.MovieSessionUpdate,
    db: Session = Depends(get_db),
):
    return session_service.update_session(
        db, session_id, session.dict(exclude_unset=True)
    )


@router.delete("/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_session(session_id: int, db: Session = Depends(get_db)):
    session_service.delete_session(db, session_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)