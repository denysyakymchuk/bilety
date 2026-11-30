from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from app.constants import constants_database

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=constants_database["MYSQL_USER"],
    password=constants_database["MYSQL_PASSWORD"],
    host=constants_database["MYSQL_HOST"],
    port=int(constants_database["MYSQL_PORT"]),
    database=constants_database["MYSQL_DATABASE"],
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()