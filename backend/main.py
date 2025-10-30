import time
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from contextlib import asynccontextmanager

from .database import get_db, engine
# Note: Database models and API routes will be added later

# --- Application Lifespan Context ---
# This function runs before the application starts and when it shuts down.
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Attempt to connect to the database to ensure it's ready
    print("Attempting to connect to the PostgreSQL database...")
    
    # Simple retry logic for database connection (since Postgres might start slower than API)
    max_retries = 15
    for i in range(max_retries):
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            print("Database connection successful!")
            break
        except Exception as e:
            if i < max_retries - 1:
                print(f"Database connection failed. Retrying in 2 seconds... ({i+1}/{max_retries})")
                time.sleep(2)
            else:
                print("FATAL: Could not connect to the database after multiple retries.")
                # We raise the error to halt the application if the DB is critical
                raise RuntimeError("Could not establish database connection.") from e
    
    yield
    
    # Shutdown: Clean up resources if necessary
    print("FastAPI application shut down.")


# --- FastAPI Application Initialization ---
app = FastAPI(
    title="ExamVault Backend API",
    description="API for managing question bank, OCR processing, and LLM orchestration.",
    version="0.1.0",
    lifespan=lifespan # Attach the lifespan context
)

# --- Routes ---

@app.get("/", tags=["Health Check"])
def read_root():
    """Root endpoint for basic connectivity check."""
    return {"message": "Welcome to ExamVault API! Check /status for database health."}

@app.get("/status", tags=["Health Check"])
def check_status(db: Session = Depends(get_db)):
    """
    Checks the overall health of the service, including the database connection.
    This endpoint will fail if the DB is down or unreachable.
    """
    try:
        # Perform a simple query to check the database connection
        db.execute(text("SELECT 1"))
        return {
            "status": "ok",
            "database": "connected",
            "service": "backend api"
        }
    except Exception as e:
        # If the database check fails, raise an internal server error
        print(f"Database check failed: {e}")
        raise HTTPException(status_code=500, detail="Database connection failed.")
