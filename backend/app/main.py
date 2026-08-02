from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.tasks import router as task_router
from backend.app.api import ai
from backend.app.api import ai_update
from backend.app.database.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="LifeOS Backend",
    version="0.1.0"
)

# ----------------------------
# CORS
# ----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# Routers
# ----------------------------

app.include_router(task_router)
app.include_router(ai.router)
app.include_router(ai_update.router)

# ----------------------------
# Health
# ----------------------------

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