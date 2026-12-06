
from fastapi import FastAPI

app = FastAPI(
    title="CivicSense API",
    description="ML-Based Smart Civic Issue Reporting and Analysis System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CivicSense!",
        "status": "API is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "CivicSense"
    }
