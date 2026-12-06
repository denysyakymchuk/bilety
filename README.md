# Cinema Ticket API

FastAPI application for managing movies, cinema halls, screening sessions, and tickets represented by `Seat` objects.

## Architecture

```mermaid
flowchart LR
    Client[Client] --> API[FastAPI]
    API --> Movies[Movies]
    API --> Halls[Halls]
    API --> Sessions[Sessions]
    Sessions -->|generates| Seats[Seats]
    Movies --> MySQL[(MySQL)]
    Halls --> MySQL
    Sessions --> MySQL
    Seats --> MySQL
```

Detailed diagrams, entity relationships, seat lifecycle, API map, and domain rules:

- [Architecture and ticket flow](docs/architecture.md)
