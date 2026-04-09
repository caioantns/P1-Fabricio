from motor.motor_asyncio import AsyncIOMotorClient

# URL correta para o Docker local
MONGO_URL = "mongodb://localhost:27018"

client = AsyncIOMotorClient(MONGO_URL)
db = client["locadora_db"]
movies_collection = db["movies"]