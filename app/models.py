import uuid

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class MovieSession(Base):
    __tablename__ = "movie_session"

    id = Column(Integer, primary_key=True, index=True)
    movie_id = Column(Integer, ForeignKey("movies.id"), nullable=False)
    hall_id = Column(Integer, ForeignKey("halls.id"), nullable=False)
    planned_time = Column(DateTime, nullable=False)

    movie = relationship("Movie", back_populates="movie_sessions")
    hall = relationship("Hall", back_populates="movie_sessions")


class Hall(Base):
    __tablename__ = "halls"

    id = Column(Integer, primary_key=True, index=True)
    number = Column(Integer)
    seats_amount = Column(Integer)
    movie_session_id = Column(Integer)
    created_at = Column(DateTime)

    movie_sessions = relationship("MovieSession", back_populates="hall")
    seats = relationship("Seat", back_populates="hall")


class Seat(Base):
    __tablename__ = "seats"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    seat_number = Column(Integer)
    hall_number = Column(Integer, ForeignKey("halls.id"), nullable=False)
    status = Column(Boolean)
    created_at = Column(DateTime)

    hall = relationship("Hall", back_populates="seats")


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    movie_session_id = Column(Integer, nullable=True)
    date = Column(DateTime)
    created_at = Column(DateTime)

    movie_sessions = relationship("MovieSession", back_populates="movie")
