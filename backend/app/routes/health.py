
from fastapi import APIRouter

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
