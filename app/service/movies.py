from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repository import movies as movie_repository


def get_movies(db: Session):
    return movie_repository.get_movies(db)


def get_movie(db: Session, movie_id: int):
    movie = movie_repository.get_movie(db, movie_id)
    if movie is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    return movie


def create_movie(db: Session, data: dict):
    return movie_repository.create_movie(db, data)


def update_movie(db: Session, movie_id: int, data: dict):
    movie = get_movie(db, movie_id)
    return movie_repository.update_movie(db, movie, data)


def delete_movie(db: Session, movie_id: int):
    movie = get_movie(db, movie_id)
    movie_repository.delete_movie(db, movie)