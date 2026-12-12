from fastapi import FastAPI

from backend.app.routes.health import router as health_router
from backend.app.routes.categories import router as categories_router
from backend.app.routes.auth import router as auth_router
from backend.app.routes.complaints import router as complaints_router
from backend.app.routes.admin import router as admin_router


app = FastAPI(
    title="CivicSense API",
    description="ML-Based Smart Civic Issue Reporting and Analysis System",
    version="1.0.0",
)

app.include_router(health_router)
app.include_router(categories_router)
app.include_router(auth_router)
app.include_router(complaints_router)
app.include_router(admin_router)