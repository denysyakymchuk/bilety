import uuid

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import relationship

from app.database import Base


class MovieSession(Base):
    __tablename__ = "movie_session"

    id = Column(Integer, primary_key=True, index=True)
    movie_id = Column(Integer, ForeignKey("movies.id"), nullable=False)
    hall_id = Column(Integer, ForeignKey("halls.id"), nullable=False)
    planned_time = Column(DateTime, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    movie = relationship("Movie", back_populates="movie_sessions")
    hall = relationship("Hall", back_populates="movie_sessions")
    seats = relationship(
        "Seat",
        back_populates="movie_session",
        cascade="all, delete-orphan",
        order_by="Seat.seat_number",
    )


class Hall(Base):
    __tablename__ = "halls"

    id = Column(Integer, primary_key=True, index=True)
    number = Column(Integer)
    seats_amount = Column(Integer)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    movie_sessions = relationship("MovieSession", back_populates="hall")
    seats = relationship("Seat", back_populates="hall")


class Seat(Base):
    __tablename__ = "seats"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    seat_number = Column(Integer, nullable=False)
    hall_number = Column(Integer, ForeignKey("halls.id"), nullable=False)
    movie_session_id = Column(
        Integer,
        ForeignKey("movie_session.id"),
        nullable=False,
    )
    status = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    hall = relationship("Hall", back_populates="seats")
    movie_session = relationship("MovieSession", back_populates="seats")


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    movie_sessions = relationship("MovieSession", back_populates="movie")
