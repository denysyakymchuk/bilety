from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app import schemas
from app.database import get_db
from app.service import movies as movie_service


router = APIRouter(prefix="/movies", tags=["movies"])


@router.get("/", response_model=list[schemas.MovieRead])
def get_movies(db: Session = Depends(get_db)):
    return movie_service.get_movies(db)


@router.post("/", response_model=schemas.MovieRead, status_code=status.HTTP_201_CREATED)
def create_movie(movie: schemas.MovieCreate, db: Session = Depends(get_db)):
    return movie_service.create_movie(db, movie.dict(exclude_unset=True))


@router.get("/{movie_id}", response_model=schemas.MovieRead)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    return movie_service.get_movie(db, movie_id)


@router.patch("/{movie_id}", response_model=schemas.MovieRead)
def update_movie(
    movie_id: int, movie: schemas.MovieUpdate, db: Session = Depends(get_db)
):
    return movie_service.update_movie(
        db, movie_id, movie.dict(exclude_unset=True)
    )


@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    movie_service.delete_movie(db, movie_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)