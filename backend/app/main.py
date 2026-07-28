from fastapi import FastAPI

from backend.app.database.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="LifeOS Backend",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "Welcome to LifeOS 🚀"}


@app.get("/health")
def health():
    return {"status": "ok"}