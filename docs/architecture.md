# Cinema Ticket Management Architecture

The application manages movies, halls, screening sessions, and the seats available for each session.

## Domain model

```mermaid
erDiagram
    MOVIE ||--o{ MOVIE_SESSION : "has"
    HALL ||--o{ MOVIE_SESSION : "hosts"
    HALL ||--o{ SEAT : "defines capacity"
    MOVIE_SESSION ||--o{ SEAT : "contains"

    MOVIE {
        int id PK
        string name
        string created_at
    }

    HALL {
        int id PK
        int number
        int seats_amount
        string created_at
    }

    MOVIE_SESSION {
        int id PK
        int movie_id FK
        int hall_id FK
        string planned_time
        string created_at
    }

    SEAT {
        string id PK
        int seat_number
        int hall_number FK
        int movie_session_id FK
        boolean status
        string created_at
    }
```

## Application layers

```mermaid
flowchart LR
    Client[API client] --> Router[FastAPI routers<br/>/api/v1]
    Router --> Service[Service layer<br/>validation]
    Service --> Repository[Repository layer<br/>SQLAlchemy]
    Repository --> Database[(MySQL)]

    subgraph Seats flow
        Router --> SessionRouter[Sessions API]
        SessionRouter --> SessionService[Session service]
        SessionService --> SessionRepository[Session repository]
        SessionRepository --> SeatCreation[Create Seat objects]
    end
```

## Session and seat lifecycle

```mermaid
sequenceDiagram
    actor User
    participant API as Sessions API
    participant Service as Session Service
    participant DB as Database

    User->>API: POST /sessions<br/>movie_id, hall_id,<br/>planned_time: YYYY-MM-DD HH:mm
    API->>Service: create_session(data)
    Service->>DB: Verify movie exists
    Service->>DB: Verify hall exists
    Service->>DB: Create MovieSession
    Service->>DB: Read Hall.seats_amount
    loop seats_amount times
        Service->>DB: Create Seat<br/>seat_number, hall_number,<br/>movie_session_id, status=false
    end
    DB-->>API: Session with nested movie and hall
    API-->>User: 201 Created
```

## Seat lifecycle

```mermaid
stateDiagram-v2
    [*] --> Available: Session created
    Available --> Reserved: PATCH /seats/{seat_id}<br/>status=true
    Reserved --> Available: PATCH /seats/{seat_id}<br/>status=false
    Available --> [*]: Session deleted
    Reserved --> [*]: Session deleted
```

## API map

```mermaid
flowchart TB
    subgraph Movies
        M1[GET /movies]
        M2[POST /movies]
        M3[GET /movies/id]
        M4[PATCH /movies/id]
        M5[DELETE /movies/id]
    end

    subgraph Halls
        H1[GET /halls]
        H2[POST /halls]
        H3[GET /halls/id]
        H4[PATCH /halls/id]
        H5[DELETE /halls/id]
    end

    subgraph Sessions
        S1[POST /sessions]
        S2[GET /sessions]
        S3[GET /sessions/id]
        S4[GET /sessions/id/seats]
        S5[PATCH /sessions/id]
        S6[DELETE /sessions/id]
    end

    subgraph Seats
        T1[GET /seats]
        T2[GET /seats/id]
        T3[PATCH /seats/id<br/>status only]
        T4[PATCH /seats/status<br/>multiple seat IDs]
    end

    S1 -->|uses movie_id and hall_id| H2
    S1 -->|returns nested movie and hall| S3
    S1 -->|generates| T1
    S4 -->|returns seat list| T1
    T3 -->|returns affected session| S3
    T4 -->|returns affected sessions| S3

## Batch seat status update

Use `PATCH /seats/status` to change the status of several seats in one transaction:

```json
{
  "seat_ids": [
    "32aef578-853f-4908-809e-380072bb7352",
    "906f783a-f385-4f6e-8087-9531a619dcf4"
  ],
  "status": true
}
```

The endpoint returns one `seat`/`session` wrapper for each changed seat. An empty list returns `422`, and missing seat IDs return `404`.

## Seat status responses

`PATCH /seats/{seat_id}` returns:

```json
{
  "seat": {},
  "session": {}
}
```

`PATCH /seats/status` returns an array of the same wrappers:

```json
[
  {
    "seat": {},
    "session": {}
  }
]
```

Each wrapper contains the changed seat and its session with nested `movie` and `hall` objects.
```

## Domain rules

1. A `MovieSession` contains the movie ID, hall ID, and planned show time.
2. Session responses include nested `movie` and `hall` objects.
3. Session responses do not include `seats`; use `GET /sessions/{id}/seats` for them.
4. A `Hall` defines `seats_amount`; it does not store ticket objects or session IDs.
5. Creating a session generates exactly `Hall.seats_amount` seat objects.
6. Every generated seat is linked to both the session and its hall.
7. Generated seat numbers are sequential from `1` to `Hall.seats_amount`.
8. Seat status starts as `false` (available).
9. Users update only the seat status; seats cannot be created or deleted through the seats API.
10. Changing a session's hall regenerates its seats.
11. Deleting a session deletes all seats generated for that session.

## Date and time format

All API date and time values use the format `YYYY-MM-DD HH:mm`.

```json
{
  "planned_time": "2026-12-06 19:30",
  "created_at": "2026-12-06 09:32"
}
```

The Swagger UI description and validation pattern use the same format.

## Automatic timestamps

`created_at` is generated automatically by the database for `Movie`, `Hall`, `Seat`, and `MovieSession`.
It is returned in read responses but is not accepted in create or update requests.

## Response shape

Creating or retrieving a session returns:

```json
{
  "id": 1,
  "movie": {
    "id": 1,
    "name": "Titanic",
    "created_at": "2026-12-06 09:32"
  },
  "hall": {
    "id": 1,
    "number": 10,
    "seats_amount": 30,
    "created_at": "2026-12-06 09:32"
  },
  "planned_time": "2026-12-06 19:30",
  "created_at": "2026-12-06 09:32"
}
```
