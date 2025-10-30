import os
import time
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Load environment variables from the root .env file
# This is crucial for running locally or when the Docker environment fails to pass all variables.
load_dotenv()

# --- Database Connection Configuration ---
POSTGRES_USER = os.getenv("POSTGRES_USER", "examuser")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "securepassword")
POSTGRES_DB = os.getenv("POSTGRES_DB", "exam_db")
# The hostname 'postgres' matches the service name in docker-compose.yml
POSTGRES_HOST = "postgres" 

# SQLAlchemy database URL
SQLALCHEMY_DATABASE_URL = (
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}/{POSTGRES_DB}"
)

# --- Engine, Session, and Base Setup ---

# The Engine is the starting point for SQLAlchemy applications.
# 'pool_pre_ping=True' helps detect and recover from lost connections gracefully.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    pool_pre_ping=True
)

# SessionLocal is a factory for new Session objects.
# The session is the actual handler for database conversations.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class is used for declaring models (tables).
Base = declarative_base()

def get_db():
    """Dependency to yield a new database session for each request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
