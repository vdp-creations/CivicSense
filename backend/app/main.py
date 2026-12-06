
from fastapi import FastAPI
from backend.app.routes.health import router as health_router

app = FastAPI(
    title="CivicSense API",
    description="ML-Based Smart Civic Issue Reporting and Analysis System",
    version="1.0.0"
)

app.include_router(health_router)


