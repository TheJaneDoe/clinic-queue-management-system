from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine
from app.models import Base

from app.routers import (
    patients,
    doctors,
    queue,
    analytics
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(patients.router)
app.include_router(doctors.router)
app.include_router(queue.router)
app.include_router(analytics.router)

@app.get("/")
def root():
    return {
        "message": "Clinic Queue Management System API is running"
    }