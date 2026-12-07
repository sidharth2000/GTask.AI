from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from gtaskbot.config import DATABASE_URL,DATA_DIR

DATA_DIR.mkdir(parents=True,exist_ok=True)

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit = False
)
