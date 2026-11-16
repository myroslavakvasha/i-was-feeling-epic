from fastapi import FastAPI

from app.routers import subgenres
from app.routers import movies

app = FastAPI(title="I Was Feeling Epic")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(subgenres.router)
app.include_router(movies.router)