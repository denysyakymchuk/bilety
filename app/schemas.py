from datetime import datetime
from typing import Annotated, Optional
from uuid import UUID

from pydantic import (
    BaseModel,
    Field,
    PlainSerializer,
    WithJsonSchema,
    conint,
    field_validator,
)


class ORMModel(BaseModel):
    class Config:
        orm_mode = True
        from_attributes = True


ReadableDatetime = Annotated[
    datetime,
    PlainSerializer(
        lambda value: value.strftime("%Y-%m-%d %H:%M"),
        return_type=str,
        when_used="json",
    ),
    WithJsonSchema(
        {
            "type": "string",
            "pattern": r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$",
            "example": "2026-12-06 19:30",
            "description": "Дата та час у форматі YYYY-MM-DD HH:mm",
        }
    ),
]


class MovieSessionBase(ORMModel):
    movie_id: int
    hall_id: int
    planned_time: ReadableDatetime = Field(
        description="Дата та час сеансу у форматі YYYY-MM-DD HH:mm",
        examples=["2026-12-06 19:30"],
    )


class MovieSessionCreate(MovieSessionBase):
    @field_validator("planned_time", mode="before")
    @classmethod
    def parse_planned_time(cls, value):
        if isinstance(value, datetime):
            return value
        if isinstance(value, str):
            try:
                return datetime.strptime(value, "%Y-%m-%d %H:%M")
            except ValueError as exc:
                raise ValueError(
                    "planned_time must use format YYYY-MM-DD HH:mm"
                ) from exc
        return value


class MovieSessionUpdate(ORMModel):
    movie_id: Optional[int] = None
    hall_id: Optional[int] = None
    planned_time: Optional[ReadableDatetime] = Field(
        default=None,
        description="Дата та час сеансу у форматі YYYY-MM-DD HH:mm",
        examples=["2026-12-06 19:30"],
    )

    @field_validator("planned_time", mode="before")
    @classmethod
    def parse_planned_time(cls, value):
        if value is None or isinstance(value, datetime):
            return value
        if isinstance(value, str):
            try:
                return datetime.strptime(value, "%Y-%m-%d %H:%M")
            except ValueError as exc:
                raise ValueError(
                    "planned_time must use format YYYY-MM-DD HH:mm"
                ) from exc
        return value


class HallBase(ORMModel):
    number: Optional[int] = None
    seats_amount: Optional[conint(ge=0)] = None


class HallCreate(HallBase):
    pass


class HallUpdate(ORMModel):
    number: Optional[int] = None
    seats_amount: Optional[conint(ge=0)] = None


class HallRead(HallBase):
    id: int
    created_at: ReadableDatetime


class SeatBase(ORMModel):
    seat_number: int
    hall_number: int
    movie_session_id: int
    status: bool = False

class SeatUpdate(ORMModel):
    status: Optional[bool] = None


class SeatStatusBatch(ORMModel):
    seat_ids: list[UUID]
    status: bool = True


class SeatRead(SeatBase):
    id: UUID
    created_at: ReadableDatetime


class MovieBase(ORMModel):
    name: str


class MovieCreate(MovieBase):
    pass


class MovieUpdate(ORMModel):
    name: Optional[str] = None


class MovieRead(MovieBase):
    id: int
    created_at: ReadableDatetime


class MovieSessionRead(ORMModel):
    id: int
    movie: MovieRead
    hall: HallRead
    planned_time: ReadableDatetime = Field(
        description="Дата та час сеансу у форматі YYYY-MM-DD HH:mm",
        examples=["2026-12-06 19:30"],
    )
    created_at: ReadableDatetime


class SeatSessionResponse(ORMModel):
    seat: SeatRead
    session: MovieSessionRead