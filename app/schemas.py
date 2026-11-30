from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class ORMModel(BaseModel):
    class Config:
        orm_mode = True
        from_attributes = True


class MovieSessionBase(ORMModel):
    movie_id: int
    hall_id: int
    planned_time: datetime


class MovieSessionCreate(MovieSessionBase):
    pass


class MovieSessionUpdate(ORMModel):
    movie_id: Optional[int] = None
    hall_id: Optional[int] = None
    planned_time: Optional[datetime] = None


class MovieSessionRead(MovieSessionBase):
    id: int


class HallBase(ORMModel):
    number: Optional[int] = None
    seats_amount: Optional[int] = None
    seats_ids: Optional[str] = None
    movie_session_id: Optional[int] = None
    created_at: Optional[datetime] = None


class HallCreate(HallBase):
    pass


class HallUpdate(ORMModel):
    number: Optional[int] = None
    seats_amount: Optional[int] = None
    seats_ids: Optional[str] = None
    movie_session_id: Optional[int] = None
    created_at: Optional[datetime] = None


class HallRead(HallBase):
    id: int


class SeatBase(ORMModel):
    seat_number: Optional[int] = None
    hall_number: int
    status: Optional[bool] = None
    created_at: Optional[datetime] = None


class SeatCreate(SeatBase):
    pass


class SeatUpdate(ORMModel):
    seat_number: Optional[int] = None
    hall_number: Optional[int] = None
    status: Optional[bool] = None
    created_at: Optional[datetime] = None


class SeatRead(SeatBase):
    id: UUID


class MovieBase(ORMModel):
    name: str
    movie_session_id: Optional[int] = None
    date: Optional[datetime] = None
    created_at: Optional[datetime] = None


class MovieCreate(MovieBase):
    pass


class MovieUpdate(ORMModel):
    name: Optional[str] = None
    movie_session_id: Optional[int] = None
    date: Optional[datetime] = None
    created_at: Optional[datetime] = None


class MovieRead(MovieBase):
    id: int