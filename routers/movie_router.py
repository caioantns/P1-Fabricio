from fastapi import APIRouter, HTTPException
from database import movies_collection
from schemas.movie_schema import MovieSchema
from bson import ObjectId

router = APIRouter(prefix="/movies", tags=["Movies"])

@router.post("/")
async def create_movie(movie: MovieSchema):
    # O await avisa ao Loop: "Vou esperar o I/O, pode seguir com outras tarefas"
    result = await movies_collection.insert_one(movie.dict())
    return {"id": str(result.inserted_id)}

@router.get("/")
async def get_movies():
    movies = []
    # O motor permite iterar de forma assíncrona sobre os resultados
    async for movie in movies_collection.find():
        movie["_id"] = str(movie["_id"])
        movies.append(movie)
    return movies

@router.get("/{id}")
async def get_movie(id: str):
    movie = await movies_collection.find_one({"_id": ObjectId(id)})
    if movie:
        movie["_id"] = str(movie["_id"])
        return movie
    raise HTTPException(status_code=404, detail="Filme não encontrado")

@router.delete("/{id}")
async def delete_movie(id: str):
    result = await movies_collection.delete_one({"_id": ObjectId(id)})
    if result.deleted_count:
        return {"message": "Filme removido com sucesso"}
    raise HTTPException(status_code=404, detail="ID inexistente")