from fastapi import FastAPI

from backend.app.api.tasks import router as task_router
from backend.app.database.database import Base, engine
from backend.app.api import ai

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="LifeOS Backend",
    version="0.1.0"
)

app.include_router(task_router)
app.include_router(ai.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to LifeOS 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "LifeOS Backend"
    }