

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from backend.app.api.v1.roadmap import router as roadmap_router
from backend.app.database import engine

from backend.app.api.v1.documents import (
    router as documents_router,
)
from backend.app.api.v1.eligibility import (
    router as eligibility_router,
)
from backend.app.api.v1.recommendations import (
    router as recommendations_router,
)
from backend.app.api.v1.scholarships import (
    router as scholarships_router,
)
from backend.app.api.v1.admission_events import (
    router as admission_events_router,
)
from backend.app.api.v1.chat import (
    router as chat_router,
)
app = FastAPI(
    title="Multilingual Admission Navigator",
    description="AI-powered admission assistance system for technical education",
    version="0.1.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(
    eligibility_router,
    prefix="/api/v1",

)

app.include_router(
    recommendations_router,
    prefix="/api/v1",
)
app.include_router(
    scholarships_router,
    prefix="/api/v1",
)
app.include_router(admission_events_router)

app.include_router(
    chat_router,
    prefix="/api/v1",
)
app.include_router(
    roadmap_router,
    prefix="/api/v1",
)

app.include_router(
    documents_router,
    prefix="/api/v1",
)
@app.get("/")
def root():
    return {
        "message": "Multilingual Admission Navigator API is running"
    }


@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }