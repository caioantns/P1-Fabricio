from fastapi import FastAPI
from routers.movie_router import router as movie_router

app = FastAPI(title="CRUD de Filmes Assíncrono")

app.include_router(movie_router)

@app.get("/")
async def root():
    return {"status": "Online", "database": "MongoDB (Async via Motor)"}