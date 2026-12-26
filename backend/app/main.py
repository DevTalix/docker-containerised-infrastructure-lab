from fastapi import FastAPI, HTTPException
from datetime import datetime, timezone
from app.database import get_db_connection

app = FastAPI(
    title="Infrastructure Management API",
    description="Containerised infrastructure deployment project",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Infrastructure API is running",
        "status": "operational"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/health/database")
def database_health():
    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()

        return {
            "database": "connected",
            "status": "healthy"
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Database connection failed: {str(error)}"
        )
