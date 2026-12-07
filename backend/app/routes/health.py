
from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.core.database import get_db

router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "Welcome to CivicSense!",
        "status": "API is running successfully"
    }


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "CivicSense"
    }


@router.get("/db-health")
def database_health_check(db: Session = Depends(get_db)):
    database_name = db.execute(
        text("SELECT DATABASE()")
    ).scalar_one()

    return {
        "status": "connected",
        "database": database_name,
        "project": "CivicSense"
    }
