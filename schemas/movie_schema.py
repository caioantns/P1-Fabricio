from pydantic import BaseModel
from typing import Optional

class MovieSchema(BaseModel):
    title: str
    director: str
    year: int
    genre: str

    # Exemplo de configuração para o Swagger (opcional)
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Inception",
                "director": "Christopher Nolan",
                "year": 2010,
                "genre": "Sci-Fi"
            }
        }