from sqlmodel import create_engine, Session
from typing import Generator
import os
from dotenv import load_dotenv

load_dotenv()

# Use SQLite for development to avoid connection issues
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo.db")

# Add connect_args={"check_same_thread": False} for SQLite
engine = create_engine(DATABASE_URL, echo=True)

def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session