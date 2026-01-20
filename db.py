# app/db.py
import os
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

DB_USERNAME=os.getenv("DB_USERNAME")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_HOST=os.getenv("DB_HOST")
DB_NAME=os.getenv("DB_NAME")
DB_PORT=os.getenv("DB_PORT")

url = URL.create(
    drivername= "postgresql+psycopg2",
    username= DB_USERNAME,
    password= DB_PASSWORD,
    host= DB_HOST,
    database= DB_NAME,
    port= DB_PORT,
)


engine = create_engine(
    url,
    pool_pre_ping=True,
    pool_size=10
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()

get_session()